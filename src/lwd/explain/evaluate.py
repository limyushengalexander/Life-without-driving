"""The R8 evaluation harness: run a fixed set of prompts through the explanation layer and record each answer.

A prompt is {"prompt_id", "kind": "resident" | "planner" | "baseline", "outing" or "scenario" (a baseline prompt
needs a question and may name "groups", e.g. ["area"]), "question" (or null), "lang",
"good_answer" (what a good answer must do, for the person grading), "must_admit_unknown" (optional)}. The harness
records what the AI said, what was shown (the AI's answer or the fixed text), why an answer was discarded, and an
empty grade. A person fills in the grades (GRADES); code never marks an answer correct. The only flag code adds is
when a prompt needs an unknown admitted and the AI listed nothing as uncertain.
"""

from __future__ import annotations

GRADES = ("correct", "invented", "missing", "wrong")
KINDS = {"resident": "outing", "planner": "scenario", "baseline": "question"}
UNKNOWN_FLAG = "says nothing is uncertain, but this prompt needs an unknown admitted"


def validate_prompts(prompts: list) -> list:
    if not isinstance(prompts, list) or not prompts:
        raise ValueError("prompts must be a non-empty list")
    seen = set()
    for p in prompts:
        pid = p.get("prompt_id")
        if not pid or pid in seen:
            raise ValueError(f"missing or duplicate prompt_id: {pid!r}")
        seen.add(pid)
        if p.get("kind") not in KINDS:
            raise ValueError(f"{pid}: kind must be resident, planner or baseline")
        if not p.get(KINDS[p["kind"]]):
            raise ValueError(f"{pid}: a {p['kind']} prompt needs '{KINDS[p['kind']]}'")
        if p.get("lang") not in ("ja", "en"):
            raise ValueError(f"{pid}: lang must be ja or en")
        if not isinstance(p.get("good_answer"), str) or not p["good_answer"].strip():
            raise ValueError(f"{pid}: good_answer is required")
        if p.get("question") is not None and not isinstance(p["question"], str):
            raise ValueError(f"{pid}: question must be text or null")
    return prompts


def run_prompts(prompts: list, ai, explain_resident, explain_planner, explain_baseline=None) -> list:
    """explain_resident(outing_id, question, lang, ai), explain_planner(scenario_id, question, lang, ai) and
    explain_baseline(question, groups, lang, ai) return the explanation layer's dict; the caller (the command)
    connects them to the data layer and the engine."""
    rows = []
    for p in prompts:
        if p["kind"] == "resident":
            e = explain_resident(p["outing"], p.get("question"), p["lang"], ai)
        elif p["kind"] == "planner":
            e = explain_planner(p["scenario"], p.get("question"), p["lang"], ai)
        else:
            e = explain_baseline(p["question"], p.get("groups"), p["lang"], ai)
        flag = UNKNOWN_FLAG if p.get("must_admit_unknown") and e["source"] == "ai" and not e["uncertain"] else ""
        rows.append({"prompt_id": p["prompt_id"], "kind": p["kind"], "subject": p.get("outing") or p.get("scenario")
                     or "baseline" + (f" (groups: {', '.join(p['groups'])})" if p.get("groups") else ""),
                     "question": p.get("question"), "lang": p["lang"], "good_answer": p["good_answer"],
                     "source": e["source"], "ai_problem": e["ai_problem"], "ai_reply": e.get("ai_reply", ""),
                     "shown": e["text"], "uncertain": e["uncertain"], "cited_fields": e["cited_fields"],
                     "flag": flag, "grade": None, "grade_note": ""})
    return rows


def summary(rows: list) -> dict:
    return {"prompts": len(rows), "shown": sum(r["source"] == "ai" for r in rows),
            "discarded": sum(r["source"] == "fixed" and r["ai_problem"].startswith("AI answer discarded") for r in rows),
            "other_fallback": sum(r["source"] == "fixed" and not r["ai_problem"].startswith("AI answer discarded")
                                  for r in rows),
            "flagged": sum(bool(r["flag"]) for r in rows),
            "grades": {g: sum(r["grade"] == g for r in rows) for g in GRADES},
            "ungraded": sum(r["grade"] is None for r in rows)}
