"""Tests for R8a–R8c: explaining a result, answering follow-up questions, and the fixed fallback (R8b).

Code calculates; the AI only explains. The AI gets the outing and its result as JSON, nothing else, and must answer
in JSON: {"answer": ..., "cited_fields": [...], "uncertain": [...]}. Code then checks the answer against that data:
every clock time, yen amount, number of minutes and known stop name it mentions must be in the data, and every cited
field must exist. Otherwise the answer is discarded and the fixed sentence (the result's own reason) is shown.
These tests use a fake AI; no network.
"""

import json

import pytest

from lwd.explain import client_from_env, explain

OUTING = {
    "outing_id": "t", "date": "2026-11-25", "origin": "遠丸団地",
    "destinations": [{"stop": "碓氷病院前", "activity_min": 90, "appointment": "09:00"}],
    "earliest_departure": "08:00", "return_deadline": "13:00",
    "walk_home_min": 0, "walk_dest_min": 0, "max_transfers": 1,
}
RESULT = {
    "outing_id": "t", "status": "works_by_timetable", "reason_code": "ok",
    "reason": "Going: the 08:13 bus from 遠丸団地 to 安中駅 (08:18), ... Home at 12:13, before 13:00.",
    "outward": {"leave_home": "08:13", "depart": "08:13", "arrive": "08:33",
                "transfers": [{"stop": "安中駅", "arrive": "08:18", "depart": "08:20", "wait_min": 2}]},
    "activity": {"start": "09:00", "end": "10:30"},
    "return": {"depart": "11:47", "arrive": "12:13", "home": "12:13",
               "transfers": [{"stop": "安中駅", "arrive": "12:05", "depart": "12:10", "wait_min": 5}]},
    "fare": {"outward_yen": 600, "return_yen": 600, "total_yen": 1200,
             "day_pass": {"price_yen": 500, "cheaper": True}},
    "notes": ["No delay data are published for these buses."],
    "data_version": "test",
}
KNOWN_STOPS = {"遠丸団地", "安中駅", "碓氷病院前", "ベイシアモール入口", "秋間公民館前"}


class FakeAI:
    """Returns a fixed reply and records what it was sent."""

    def __init__(self, reply=None, stop_reason="end_turn", error=None):
        self.reply, self.stop_reason, self.error = reply, stop_reason, error
        self.calls = []

    def complete(self, system, messages):
        self.calls.append({"system": system, "messages": messages})
        if self.error:
            raise self.error
        text = self.reply if isinstance(self.reply, str) else json.dumps(self.reply, ensure_ascii=False)
        return {"text": text, "stop_reason": self.stop_reason}


def answer(text, cited=("result.outward.depart",), uncertain=()):
    return {"answer": text, "cited_fields": list(cited), "uncertain": list(uncertain)}


def run(reply, **kw):
    ai = kw.pop("ai", None) or FakeAI(reply)
    return explain(OUTING, RESULT, ai, known_stops=KNOWN_STOPS, **kw), ai


# --- R8b: always a result, even without the AI -------------------------------------------


def test_without_an_ai_the_fixed_sentence_is_shown():
    e = explain(OUTING, RESULT, None)
    assert (e["source"], e["text"]) == ("fixed", RESULT["reason"])
    assert e["ai_problem"] == "no AI configured"


def test_ai_error_falls_back_to_the_fixed_sentence():
    e, _ = run(None, ai=FakeAI(error=RuntimeError("timeout")))
    assert e["source"] == "fixed" and "timeout" in e["ai_problem"]


@pytest.mark.parametrize("lang", ["en", "ja"])
def test_rejected_follow_up_keeps_the_result_with_evidence_and_explicit_uncertainty(lang):
    rejected = "Take a different bus at 08:45."
    e, _ = run(answer(rejected), question="What if I leave later?", lang=lang)
    assert e["source"] == "fixed" and "08:45" in e["ai_problem"]
    assert e["text"].endswith(RESULT["reason"])
    assert e["text"] != RESULT["reason"] and e["uncertain"]
    assert e["cited_fields"] == ["result.reason"]
    assert rejected not in e["text"] and e["ai_reply"] == rejected


def test_refusal_falls_back_to_the_fixed_sentence():
    e, _ = run(answer("..."), ai=FakeAI(answer("x"), stop_reason="refusal"))
    assert e["source"] == "fixed" and "refus" in e["ai_problem"]


def test_reply_that_is_not_json_is_discarded():
    e, _ = run("8時13分のバスに乗ってください。")
    assert e["source"] == "fixed" and "JSON" in e["ai_problem"]


def test_reply_wrapped_in_a_code_fence_is_still_read():
    e, _ = run("```json\n" + json.dumps(answer("8時13分に遠丸団地を出ます。"), ensure_ascii=False) + "\n```")
    assert e["source"] == "ai"


# --- R8a: an answer grounded in the data is shown --------------------------------------------


def test_grounded_answer_is_shown_with_its_citations():
    text = "8時13分に遠丸団地を出て、安中駅で2分待って乗り換え、8:33に碓氷病院前に着きます。帰りは12:13に家に着きます。運賃は1,200円、1日券なら500円です。"
    e, _ = run(answer(text, cited=["result.outward.depart", "result.fare.total_yen"]))
    assert (e["source"], e["text"]) == ("ai", text)
    assert e["cited_fields"] == ["result.outward.depart", "result.fare.total_yen"]


def test_uncertainty_is_passed_through():
    e, _ = run(answer("8時13分のバスです。", uncertain=["バスが遅れたときのことは分からない"]))
    assert e["uncertain"] == ["バスが遅れたときのことは分からない"]


# --- Code checks the answer against the data ---------------------------------------------------


@pytest.mark.parametrize("bad, what", [
    ("8時45分のバスに乗ります。", "08:45"),            # a time not in the data
    ("帰りは12:30に着きます。", "12:30"),
    ("運賃は合計900円です。", "900"),                 # a yen amount not in the data
    ("運賃は¥1,000です。", "1000"),
    ("安中駅で7分待ちます。", "7"),                   # minutes not in the data
    ("ベイシアモール入口で乗り換えます。", "ベイシアモール入口"),  # a known stop that is not in the data
])
def test_answers_with_facts_not_in_the_data_are_discarded(bad, what):
    e, _ = run(answer(bad))
    assert e["source"] == "fixed" and what in e["ai_problem"]


def test_citing_a_field_that_does_not_exist_is_discarded():
    e, _ = run(answer("8時13分のバスです。", cited=["result.outward.platform"]))
    assert e["source"] == "fixed" and "result.outward.platform" in e["ai_problem"]


def test_times_and_amounts_from_the_outing_itself_are_allowed():
    e, _ = run(answer("9時の予約で、90分いる予定です。13:00までに帰ります。", cited=["outing.return_deadline"]))
    assert e["source"] == "ai"


def test_cited_list_index_paths_work():
    e, _ = run(answer("安中駅で2分待ちます。", cited=["result.outward.transfers.0.wait_min"]))
    assert e["source"] == "ai"


# --- R8c: follow-up questions --------------------------------------------------------------------


def test_follow_up_question_is_sent_with_the_same_data():
    e, ai = run(answer("結果には書いていません。", cited=[], uncertain=["雨の日のこと"]), question="雨の日でも大丈夫？")
    assert e["source"] == "ai"
    sent = ai.calls[0]["messages"]
    assert sent[-1]["role"] == "user" and "雨の日でも大丈夫？" in sent[-1]["content"]
    assert json.dumps(RESULT, ensure_ascii=False, sort_keys=True) in sent[0]["content"]


def test_earlier_turns_are_kept_for_follow_ups():
    history = [{"role": "user", "content": "何時に出る？"}, {"role": "assistant", "content": "8時13分です。"}]
    _, ai = run(answer("8時13分です。"), question="帰りは？", history=history)
    roles = [m["role"] for m in ai.calls[0]["messages"]]
    assert roles == ["user", "user", "assistant", "user"]


# --- What the AI is told ---------------------------------------------------------------------------


def test_the_ai_gets_only_the_outing_and_result_and_the_rules():
    _, ai = run(answer("8時13分のバスです。"))
    system = ai.calls[0]["system"]
    for rule in ("only", "JSON", "cited_fields", "uncertain", "timetable"):
        assert rule in system
    data = json.loads(ai.calls[0]["messages"][0]["content"].split("DATA:\n", 1)[1].split("\n\n", 1)[0])
    assert set(data) == {"outing", "result"}


def test_language_can_be_english():
    _, ai = run(answer("Take the 08:13 bus."), lang="en")
    assert "English" in ai.calls[0]["system"]
    _, ai = run(answer("8時13分のバスです。"))
    assert "Japanese" in ai.calls[0]["system"]


# --- Configuration ---------------------------------------------------------------------------------


def test_no_key_means_no_ai():
    ai, why = client_from_env({})
    assert ai is None and "LWD_AI_API_KEY" in why


def test_key_without_endpoint_or_model_means_no_ai():
    ai, why = client_from_env({"LWD_AI_API_KEY": "sk-test"})
    assert ai is None and "LWD_AI_BASE_URL" in why


def test_full_configuration_builds_a_client_without_calling_the_network():
    pytest.importorskip("anthropic")
    ai, why = client_from_env({"LWD_AI_API_KEY": "sk-test", "LWD_AI_BASE_URL": "https://example.org",
                               "LWD_AI_MODEL": "claude-opus-5-5"})
    assert ai is not None and why == "" and ai.model == "claude-opus-5-5"


def test_times_the_person_asked_about_may_be_repeated_back():
    e, _ = run(answer("12時に終わった場合のことは、結果には書いていません。", cited=[]),
               question="病院が長引いて12時に終わったら？")
    assert e["source"] == "ai"


def test_a_time_neither_in_the_data_nor_asked_is_still_discarded():
    e, _ = run(answer("12時に終わったら、12:40のバスがあります。", cited=[]), question="12時に終わったら？")
    assert e["source"] == "fixed" and "12:40" in e["ai_problem"]


def test_a_duration_in_hours_is_not_read_as_a_clock_time():
    e, _ = run(answer("病院には1時間半いて、2時間後に帰ります。", cited=[]))
    assert e["source"] == "ai", e["ai_problem"]


def test_the_ai_never_gets_the_expected_answer_or_the_hand_check_notes():
    outing = dict(OUTING, expected={"status": "works_by_timetable"}, reference_check={"reasoning": "from the PDF"},
                  about={"who": "x"})
    outing["destinations"] = [dict(OUTING["destinations"][0], about="y")]
    ai = FakeAI(answer("8時13分のバスです。"))
    explain(outing, RESULT, ai, known_stops=KNOWN_STOPS)
    sent = ai.calls[0]["messages"][0]["content"]
    for word in ("expected", "reference_check", "from the PDF", '"about"'):
        assert word not in sent
    assert "遠丸団地" in sent and "earliest_departure" in sent
