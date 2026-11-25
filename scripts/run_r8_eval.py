"""Run the R8 evaluation prompts through the explanation layer and save the answers for a person to grade.

Usage: uv run --extra ai python scripts/run_r8_eval.py [--prompts evals/r8-prompts.json] [--out FILE]
       [--db data/lwd.sqlite] [--store data/app.sqlite] [--feed-id ID]
       uv run python scripts/run_r8_eval.py --summary evals/results/FILE.json

The first form calls the AI once per prompt (settings from the environment or .env, D-45) and writes a JSON file
with, for each prompt, what the AI said, what was shown and why an answer was discarded, and an empty "grade".
A person fills in each grade (correct, invented, missing, wrong) and a note; the second form prints the counts.
Without AI settings every answer is the fixed text, which is recorded as such. Exits 2 when it cannot run.
"""

from __future__ import annotations

import argparse
import json
import os
import sys
from contextlib import closing
from datetime import date, datetime
from pathlib import Path
from zoneinfo import ZoneInfo

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))

from lwd.data.baseline import read_baseline
from lwd.data.outings import list_outings, load_fictional_checks, load_outing, load_scenario
from lwd.data.timetable import feed_ids, load_day, load_trips, open_database
from lwd.engine.inputs import validate_outing
from lwd.engine.journey import check_outing
from lwd.engine.groups import group_checks
from lwd.engine.scenarios import apply_changes, compare, validate_scenario
from lwd.explain import client_from_env, explain, explain_baseline, explain_comparison, read_env_file
from lwd.explain.evaluate import run_prompts, summary, validate_prompts


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--prompts", default=str(ROOT / "evals" / "r8-prompts.json"))
    parser.add_argument("--out")
    parser.add_argument("--db", default=str(ROOT / "data" / "lwd.sqlite"))
    parser.add_argument("--store", default=str(ROOT / "data" / "app.sqlite"))
    parser.add_argument("--feed-id")
    parser.add_argument("--summary", help="print the counts of a saved (graded) results file")
    args = parser.parse_args(argv)
    if args.summary:
        rows = json.loads(Path(args.summary).read_text(encoding="utf-8"))["rows"]
        print(json.dumps(summary(rows), indent=2))
        return 0
    try:
        prompts = validate_prompts(json.loads(Path(args.prompts).read_text(encoding="utf-8"))["prompts"])
        conn = open_database(args.db)
    except (OSError, ValueError, KeyError, json.JSONDecodeError) as exc:
        print(f"Cannot run: {exc}", file=sys.stderr)
        return 2
    settings = {**read_env_file(ROOT / ".env"), **{k: v for k, v in os.environ.items() if k.startswith("LWD_AI_")}}
    ai, why = client_from_env(settings)
    with closing(conn):
        ids = feed_ids(conn)
        feed_id = args.feed_id or (ids[0] if len(ids) == 1 else None)
        if feed_id is None:
            print(f"Cannot run: the database has {len(ids)} feeds; choose one with --feed-id.", file=sys.stderr)
            return 2
        trips = load_trips(conn, feed_id)

        def day_for(outing):
            return load_day(conn, feed_id, date.fromisoformat(outing["date"]))

        def explain_resident(outing_id, question, lang, client):
            outing = validate_outing(load_outing(ROOT / "outings" / f"{outing_id}.json"))
            day = day_for(outing)
            return explain(outing, check_outing(outing, day), client, question=question, lang=lang,
                           known_stops=day.stop_names)

        def explain_planner(scenario_id, question, lang, client):
            scenario = validate_scenario(load_scenario(ROOT / "scenarios" / f"{scenario_id}.json"))
            checked, stops = [], set()
            for o in (validate_outing(o) for o in list_outings(ROOT / "outings")):
                day = day_for(o)
                stops |= day.stop_names
                checked.append((o["outing_id"], check_outing(o, day),
                                check_outing(o, apply_changes(day, scenario["changes"], trips))))
            return explain_comparison(compare(scenario, checked), client, question=question, lang=lang,
                                      known_stops=stops)

        def explain_on_baseline(question, groups, lang, client):
            snapshot = read_baseline(args.store)
            if snapshot is None:
                raise ValueError(f"no stored baseline in {args.store}; run scripts/prepare_demo.py first")
            stops = set().union(*(day_for(r["outing"]).stop_names for r in snapshot["rows"]))
            grouped = None
            if groups:
                rows = []
                for r in load_fictional_checks(ROOT / "fictional" / "checks.json"):
                    o = validate_outing(r["outing"])
                    rows.append({"check_id": r["check_id"], "area": r["area"], "purpose": r["purpose"],
                                 "earliest_departure": o["earliest_departure"],
                                 "status": check_outing(o, day_for(o))["status"]})
                grouped = group_checks(rows, by=tuple(groups), k=5)
            return explain_baseline(snapshot, client, question=question, groups=grouped, lang=lang, known_stops=stops)

        rows = run_prompts(prompts, ai, explain_resident, explain_planner, explain_on_baseline)
    now = datetime.now(ZoneInfo("America/New_York"))
    out = Path(args.out) if args.out else ROOT / "evals" / "results" / f"r8-{now:%Y%m%d-%H%M}.json"
    out.parent.mkdir(parents=True, exist_ok=True)
    record = {"run_at_boston": now.isoformat(timespec="seconds"), "prompts_file": Path(args.prompts).name,
              "model": settings.get("LWD_AI_MODEL") if ai else None, "ai": "configured" if ai else f"none ({why})",
              "feed_id": feed_id, "summary": summary(rows), "rows": rows}
    out.write_text(json.dumps(record, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    for r in rows:
        print(f"{r['prompt_id']} {r['kind']:8} {r['subject']:20} {r['source']:5} {r['flag'] or r['ai_problem']}")
    print(json.dumps(record["summary"]))
    print(f"Saved: {out.relative_to(ROOT) if out.is_relative_to(ROOT) else out}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
