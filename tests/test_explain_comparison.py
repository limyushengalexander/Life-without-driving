"""Tests for P1 (Tier 2): the planner AI explains a scenario comparison (R8a applied to R6 results).

The AI receives only the comparison (the scenario, the counts and each outing's before/after result) and answers in
the same JSON as R8. Code checks it as for residents (times, yen, minutes, stops, cited fields) and also checks every
count of outings and every outing id it mentions. Otherwise, or without an AI, a fixed summary written by code is
shown. Fake AI; no network.
"""

import json

import pytest

from lwd.engine.scenarios import compare
from lwd.explain import check_comparison_answer, comparison_summary, explain_comparison

SCENARIO = {"scenario_id": "s1", "title": "Cut the 11:35 KS trip",
            "changes": [{"op": "remove_trip", "trip_id": "KS-1135"}]}


def result(status, reason_code, home=None):
    r = {"status": status, "reason_code": reason_code, "reason": f"{status} {reason_code}"}
    if home:
        r["outward"] = {"leave_home": "08:13", "depart": "08:13", "arrive": "08:33"}
        r["return"] = {"depart": "11:47", "arrive": home, "home": home}
    return r


COMPARISON = {
    "scenario_id": "s1", "title": "Cut the 11:35 KS trip",
    "counts": {"improved": 0, "worsened": 2, "unchanged": 1, "unresolved": 1},
    "outings": [
        {"outing_id": "hc-001", "label": "worsened", "why": "before: works, home 12:28; after: no_suitable_journey",
         "before": result("works_by_timetable", "ok", "12:28"), "after": result("no_suitable_journey", "return_after_deadline")},
        {"outing_id": "tc-001", "label": "worsened", "why": "before: works, home 12:13; after: no_suitable_journey",
         "before": result("works_by_timetable", "ok", "12:13"), "after": result("no_suitable_journey", "return_after_deadline")},
        {"outing_id": "hc-003", "label": "unchanged", "why": "same",
         "before": result("works_by_timetable", "ok", "10:16"), "after": result("works_by_timetable", "ok", "10:16")},
        {"outing_id": "hc-005", "label": "unresolved", "why": "date outside the timetable",
         "before": result("unable_to_determine", "date_outside_timetable"),
         "after": result("unable_to_determine", "date_outside_timetable")},
    ],
}


class FakeAI:
    def __init__(self, reply=None, error=None):
        self.reply, self.error, self.calls = reply, error, []

    def complete(self, system, messages):
        self.calls.append({"system": system, "messages": messages})
        if self.error:
            raise self.error
        return {"text": json.dumps(self.reply, ensure_ascii=False), "stop_reason": "end_turn"}


def answer(text, cited=("comparison.counts.worsened",)):
    return {"answer": text, "cited_fields": list(cited), "uncertain": []}


def run(reply, **kw):
    ai = FakeAI(reply)
    return explain_comparison(COMPARISON, ai, known_stops={"安中駅", "遠丸団地"}, **kw), ai


# --- Fixed summary (no AI, or a discarded answer) --------------------------------------------


def test_without_an_ai_a_fixed_summary_from_code_is_shown():
    e = explain_comparison(COMPARISON, None, lang="en")
    assert e["source"] == "fixed" and e["ai_problem"] == "no AI configured"
    for part in ("Cut the 11:35 KS trip", "worsened 2", "hc-001", "tc-001", "unresolved 1", "hc-005"):
        assert part in e["text"]


def test_fixed_summary_in_japanese():
    e = explain_comparison(COMPARISON, None, lang="ja")
    assert "悪化 2件" in e["text"] and "hc-001" in e["text"]


def test_ai_error_gives_the_fixed_summary():
    e = explain_comparison(COMPARISON, FakeAI(error=RuntimeError("timeout")))
    assert e["source"] == "fixed" and "timeout" in e["ai_problem"]


@pytest.mark.parametrize("lang,notice", [
    ("en", "I could not provide a verified answer to your question."),
    ("ja", "この質問には、根拠を確認できた回答を返せませんでした。"),
])
@pytest.mark.parametrize("failure", ["unconfigured", "error", "malformed", "unsupported"])
def test_question_fallback_admits_the_unanswered_question_and_cites_the_calculation(lang, notice, failure):
    raw = "999 outings are restored by an alternative bus."
    clients = {
        "unconfigured": None,
        "error": FakeAI(error=RuntimeError("private-provider-error")),
        "malformed": FakeAI({"unexpected": "private-provider-response"}),
        "unsupported": FakeAI(answer(raw)),
    }
    original = json.loads(json.dumps(COMPARISON))
    e = explain_comparison(COMPARISON, clients[failure], question="What alternative could help?", lang=lang)
    assert e["source"] == "fixed"
    assert e["text"].startswith(notice)
    assert comparison_summary(COMPARISON, lang) in e["text"]
    assert e["uncertain"]
    assert {"comparison.title", "comparison.counts", "comparison.outings"} <= set(e["cited_fields"])
    assert check_comparison_answer(e["text"], e["cited_fields"], {"comparison": COMPARISON}) is None
    assert raw not in e["text"] and "private-provider" not in e["text"]
    assert COMPARISON == original
    if failure == "unsupported":
        assert e["ai_reply"] == raw and "999" in e["ai_problem"]


# --- Grounded answers are shown -----------------------------------------------------------------


def test_grounded_answer_is_shown():
    text = "11:35 の便をなくすと、2件が悪化します（hc-001 と tc-001）。どちらも帰りが間に合わなくなります。1件は判断できません（hc-005）。"
    e, _ = run(answer(text, cited=["comparison.counts.worsened", "comparison.outings.0.label"]))
    assert (e["source"], e["text"]) == ("ai", text)


def test_the_ai_gets_only_the_comparison_and_the_planner_rules():
    _, ai = run(answer("2件が悪化します。"))
    system = ai.calls[0]["system"]
    for rule in ("planner", "only", "JSON", "cited_fields", "timetable"):
        assert rule in system
    data = json.loads(ai.calls[0]["messages"][0]["content"].split("DATA:\n", 1)[1].split("\n\n", 1)[0])
    assert set(data) == {"comparison"}


def test_follow_up_question_about_the_comparison():
    e, ai = run(answer("データには、乗客の数は入っていません。", cited=[]), question="何人が困る？")
    assert e["source"] == "ai" and "何人が困る？" in ai.calls[0]["messages"][-1]["content"]


# --- Code checks -----------------------------------------------------------------------------------


def test_a_wrong_count_of_outings_is_discarded():
    e, _ = run(answer("5件が悪化します。"))
    assert e["source"] == "fixed" and "count" in e["ai_problem"] and "5" in e["ai_problem"]


def test_a_count_in_english_is_checked_too():
    assert run(answer("2 outings get worse."))[0]["source"] == "ai"
    assert run(answer("3 outings get worse."))[0]["source"] == "fixed"


def test_an_outing_id_not_in_the_comparison_is_discarded():
    e, _ = run(answer("hc-002 も悪化します。"))
    assert e["source"] == "fixed" and "hc-002" in e["ai_problem"]


def test_a_time_not_in_the_comparison_is_discarded():
    e, _ = run(answer("hc-001 は 14:28 に帰れます。"))
    assert e["source"] == "fixed" and "14:28" in e["ai_problem"]


def test_a_cited_field_must_be_in_the_comparison():
    e, _ = run(answer("2件が悪化します。", cited=["result.outward.depart"]))
    assert e["source"] == "fixed" and "result.outward.depart" in e["ai_problem"]


# --- The comparison itself (engine) ------------------------------------------------------------


def test_compare_counts_labels_from_checked_pairs():
    pairs = [(row["outing_id"], row["before"], row["after"]) for row in COMPARISON["outings"]]
    c = compare(SCENARIO, pairs)
    assert c["counts"] == {"improved": 0, "worsened": 2, "unchanged": 1, "unresolved": 1}
    assert [r["label"] for r in c["outings"]] == ["worsened", "worsened", "unchanged", "unresolved"]
    assert (c["scenario_id"], c["title"]) == ("s1", "Cut the 11:35 KS trip")


def test_a_yen_amount_written_in_a_reason_is_in_the_data():
    comparison = json.loads(json.dumps(COMPARISON))
    comparison["outings"][2]["after"]["reason"] = "The fare is ¥600 in cash, over the budget of ¥400."
    e = explain_comparison(comparison, FakeAI(answer("hc-003 は予算 400円を超えます。")), known_stops=set())
    assert e["source"] == "ai"
