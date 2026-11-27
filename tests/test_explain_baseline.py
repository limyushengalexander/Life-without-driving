"""Tests for P2 (Tier 3): the planner asks the AI about the baseline (R8c on the baseline), optionally with the
grouped fictional checks (R9).

The AI gets only the baseline summary (counts per status, and each reference outing with its result) and, if given,
the grouped counts. Code checks the answer as for P1: times, yen, minutes, stops, cited fields, counts and outing
ids must be in the data. Otherwise a fixed summary written by code. Fake AI; no network.
"""

import json

import pytest

from lwd.explain import baseline_data, explain_baseline

SNAPSHOT = {
    "baseline_id": "b1", "created_at": "2026-11-20T00:00:00Z", "feed": {"feed_id": "f", "feed_version": "v"},
    "rows": [
        {"outing": {"outing_id": "hc-001", "origin": "みのりが丘３番街"},
         "result": {"status": "works_by_timetable", "reason_code": "ok", "reason": "Home at 12:28.",
                    "return": {"home": "12:28"}}},
        {"outing": {"outing_id": "hc-002", "origin": "みのりが丘３番街"},
         "result": {"status": "no_suitable_journey", "reason_code": "return_after_last_departure", "reason": "No bus back."}},
        {"outing": {"outing_id": "hc-005", "origin": "安中駅"},
         "result": {"status": "unable_to_determine", "reason_code": "date_outside_timetable", "reason": "Outside."}},
    ],
}
GROUPS = {"label": "Counts of checks of fictional outings, not residents", "by": ["area"], "k": 5,
          "groups": [{"area": "秋間", "checks": 20, "works_by_timetable": 7, "no_suitable_journey": 13,
                      "unable_to_determine": 0}], "hidden_groups": 0, "shown_checks": 20}


class FakeAI:
    def __init__(self, reply):
        self.reply, self.calls = reply, []

    def complete(self, system, messages):
        self.calls.append({"system": system, "messages": messages})
        return {"text": json.dumps(self.reply, ensure_ascii=False), "stop_reason": "end_turn"}


def answer(text, cited=()):
    return {"answer": text, "cited_fields": list(cited), "uncertain": []}


def ask(reply, question="行けない外出はどれ？", groups=None, **kw):
    ai = FakeAI(reply)
    return explain_baseline(SNAPSHOT, ai, question=question, groups=groups, known_stops={"安中駅"}, **kw), ai


def test_baseline_data_counts_statuses_and_keeps_each_outing():
    d = baseline_data(SNAPSHOT)
    assert d["counts"] == {"works_by_timetable": 1, "no_suitable_journey": 1, "unable_to_determine": 1}
    assert [o["outing_id"] for o in d["outings"]] == ["hc-001", "hc-002", "hc-005"]
    assert d["baseline_id"] == "b1"


def test_without_an_ai_a_fixed_summary():
    e = explain_baseline(SNAPSHOT, None, question="x", lang="en")
    assert e["source"] == "fixed"
    for part in ("b1", "3 reference outings", "works by the timetable 1", "hc-002", "hc-005"):
        assert part in e["text"]


@pytest.mark.parametrize("lang", ["en", "ja"])
def test_rejected_baseline_question_cites_the_retained_summary_and_admits_uncertainty(lang):
    rejected = "hc-999 can make that outing."
    e, _ = ask(answer(rejected), question="Which other outing would work?", lang=lang)
    assert e["source"] == "fixed" and "hc-999" in e["ai_problem"]
    assert e["uncertain"]
    assert {"baseline.baseline_id", "baseline.counts", "baseline.outings"} <= set(e["cited_fields"])
    assert "hc-002" in e["text"] and "hc-005" in e["text"]
    assert rejected not in e["text"] and e["ai_reply"] == rejected


def test_grounded_answer_is_shown_and_only_baseline_data_is_sent():
    e, ai = ask(answer("行けないのは1件（hc-002）で、帰りのバスがありません。判断できないのが1件（hc-005）です。",
                       cited=["baseline.counts.no_suitable_journey", "baseline.outings.1.result.reason_code"]))
    assert e["source"] == "ai"
    data = json.loads(ai.calls[0]["messages"][0]["content"].split("DATA:\n", 1)[1].split("\n\n", 1)[0])
    assert set(data) == {"baseline"}
    assert "planner" in ai.calls[0]["system"] and "baseline" in ai.calls[0]["system"]


def test_groups_are_sent_when_given_and_their_counts_may_be_used():
    e, ai = ask(answer("秋間の架空の判定20件のうち、7件が行けます。", cited=["groups.groups.0.checks"]), groups=GROUPS)
    assert e["source"] == "ai"
    data = json.loads(ai.calls[0]["messages"][0]["content"].split("DATA:\n", 1)[1].split("\n\n", 1)[0])
    assert set(data) == {"baseline", "groups"}


def test_wrong_count_unknown_outing_and_bad_citation_are_discarded():
    assert "count" in ask(answer("行けないのは4件です。"))[0]["ai_problem"]
    assert "hc-009" in ask(answer("hc-009 は行けません。"))[0]["ai_problem"]
    assert "comparison.counts" in ask(answer("1件です。", cited=["comparison.counts"]))[0]["ai_problem"]


def test_a_time_not_in_the_baseline_is_discarded():
    e, _ = ask(answer("hc-001 は 13:28 に帰ります。"))
    assert e["source"] == "fixed" and "13:28" in e["ai_problem"]


def test_baseline_outings_are_sent_without_expected_answers_or_notes():
    snap = json.loads(json.dumps(SNAPSHOT))
    snap["rows"][0]["outing"].update(expected={"status": "x"}, reference_check={"reasoning": "PDF"}, about={"who": "y"})
    d = baseline_data(snap)
    assert not {"expected", "reference_check", "about"} & set(d["outings"][0]["outing"])
