"""Tests for the R8 evaluation harness ([P] = 10 for Tier 2, 20 for Tier 3).

Each prompt names an outing (resident) or a scenario (planner), an optional question, a language and what a good
answer must do. The harness runs each prompt through the explanation layer and records the AI's own reply, whether
the code check showed or discarded it, and an empty grade for a person to fill in. The person grades; code never
marks an answer correct. Fake AI here; no network.
"""

import json

import pytest

from lwd.explain.evaluate import GRADES, run_prompts, summary, validate_prompts

PROMPTS = [
    {"prompt_id": "p01", "kind": "resident", "outing": "tc-001", "question": None, "lang": "ja",
     "good_answer": "Gives the 08:13 departure and 12:13 home; says by the published timetable."},
    {"prompt_id": "p02", "kind": "resident", "outing": "tc-001", "question": "バスが遅れたら？", "lang": "ja",
     "good_answer": "Says there are no delay data; does not guess.", "must_admit_unknown": True},
    {"prompt_id": "p03", "kind": "planner", "scenario": "s1", "question": None, "lang": "en",
     "good_answer": "Two outings worsened (hc-001, tc-001); hc-005 unresolved."},
]


class FakeAI:
    def __init__(self, replies):
        self.replies, self.calls = list(replies), 0

    def complete(self, system, messages):
        self.calls += 1
        return {"text": json.dumps(self.replies.pop(0), ensure_ascii=False), "stop_reason": "end_turn"}


def fake_explain_resident(outing_id, question, lang, ai):
    from lwd.explain import explain
    outing = {"outing_id": outing_id, "origin": "遠丸団地"}
    result = {"status": "works_by_timetable", "reason": "fixed reason", "outward": {"depart": "08:13"},
              "return": {"home": "12:13"}}
    return explain(outing, result, ai, question=question, lang=lang, known_stops={"遠丸団地", "安中駅"})


def fake_explain_planner(scenario_id, question, lang, ai):
    from lwd.explain import explain_comparison
    comparison = {"scenario_id": scenario_id, "title": "t", "counts": {"improved": 0, "worsened": 2,
                  "unchanged": 0, "unresolved": 0},
                  "outings": [{"outing_id": "hc-001", "label": "worsened"}, {"outing_id": "tc-001", "label": "worsened"}]}
    return explain_comparison(comparison, ai, question=question, lang=lang)


def reply(text, uncertain=()):
    return {"answer": text, "cited_fields": [], "uncertain": list(uncertain)}


def run(replies):
    ai = FakeAI(replies)
    return run_prompts(validate_prompts(PROMPTS), ai, fake_explain_resident, fake_explain_planner), ai


def test_each_prompt_is_recorded_with_the_ai_reply_and_the_check():
    rows, ai = run([reply("8:13 に出て 12:13 に帰ります。"), reply("遅れのデータはありません。", ["遅れ"]),
                    reply("2 outings get worse: hc-001 and tc-001.")])
    assert ai.calls == 3
    assert [r["prompt_id"] for r in rows] == ["p01", "p02", "p03"]
    assert all(r["source"] == "ai" and r["grade"] is None for r in rows)
    assert rows[1]["uncertain"] == ["遅れ"]
    assert rows[0]["good_answer"] == PROMPTS[0]["good_answer"]


def test_a_discarded_reply_is_kept_for_the_person_to_see():
    rows, _ = run([reply("8:45 に出ます。"), reply("遅れません。"), reply("5 outings get worse.")])
    assert rows[0]["source"] == "fixed" and "08:45" in rows[0]["ai_problem"]
    assert rows[0]["ai_reply"] == "8:45 に出ます。"  # what the AI said, not only what was shown
    assert rows[0]["shown"] == "fixed reason"


def test_summary_counts_shown_discarded_and_grades():
    rows, _ = run([reply("8:13 です。"), reply("遅れのデータはありません。"), reply("5 outings get worse.")])
    rows[0]["grade"], rows[1]["grade"] = "correct", "correct"
    s = summary(rows)
    assert (s["prompts"], s["shown"], s["discarded"]) == (3, 2, 1)
    assert s["grades"]["correct"] == 2 and s["ungraded"] == 1


def test_must_admit_unknown_is_flagged_when_nothing_is_uncertain():
    rows, _ = run([reply("8:13 です。"), reply("大丈夫です。"), reply("2 outings get worse.")])
    assert rows[1]["flag"] == "says nothing is uncertain, but this prompt needs an unknown admitted"
    assert rows[0]["flag"] == ""


@pytest.mark.parametrize("bad", [
    [{"prompt_id": "p", "kind": "resident", "question": None, "lang": "ja", "good_answer": "x"}],  # no outing
    [{"prompt_id": "p", "kind": "planner", "question": None, "lang": "ja", "good_answer": "x"}],  # no scenario
    [{"prompt_id": "p", "kind": "other", "outing": "a", "question": None, "lang": "ja", "good_answer": "x"}],
    [{"prompt_id": "p", "kind": "resident", "outing": "a", "question": None, "lang": "fr", "good_answer": "x"}],
    [{"prompt_id": "p", "kind": "resident", "outing": "a", "question": None, "lang": "ja", "good_answer": ""}],
    [PROMPTS[0], dict(PROMPTS[0])],  # duplicate id
])
def test_prompts_are_validated(bad):
    with pytest.raises(ValueError):
        validate_prompts(bad)


def test_grades_are_a_fixed_list():
    assert GRADES == ("correct", "invented", "missing", "wrong")


def test_the_draft_prompt_set_is_valid_and_has_ten_prompts():
    from pathlib import Path
    data = json.loads((Path(__file__).resolve().parent.parent / "evals" / "r8-prompts.json").read_text(encoding="utf-8"))
    prompts = validate_prompts(data["prompts"])
    assert len(prompts) >= 10
    assert {"resident", "planner"} <= {p["kind"] for p in prompts}
    assert any(p.get("must_admit_unknown") for p in prompts)


def test_baseline_prompts_need_a_question_and_are_run_through_the_baseline_function():
    with pytest.raises(ValueError):
        validate_prompts([{"prompt_id": "b", "kind": "baseline", "question": None, "lang": "ja", "good_answer": "x"}])
    prompts = validate_prompts([{"prompt_id": "b", "kind": "baseline", "question": "どれが行けない？", "groups": ["area"],
                                 "lang": "ja", "good_answer": "Names the failing outings."}])
    seen = []

    def fake_baseline(question, groups, lang, ai):
        seen.append((question, groups))
        return {"source": "fixed", "text": "summary", "cited_fields": [], "uncertain": [], "ai_problem": "no AI configured"}

    rows = run_prompts(prompts, None, None, None, fake_baseline)
    assert seen == [("どれが行けない？", ["area"])] and rows[0]["subject"] == "baseline (groups: area)"


def test_the_tier_3_prompt_set_has_twenty_prompts_of_all_three_kinds():
    from pathlib import Path
    data = json.loads((Path(__file__).resolve().parent.parent / "evals" / "r8-prompts.json").read_text(encoding="utf-8"))
    prompts = validate_prompts(data["prompts"])
    assert len(prompts) == 20 and {p["kind"] for p in prompts} == {"resident", "planner", "baseline"}
