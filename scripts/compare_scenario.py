"""Apply one timetable change (scenario) and show how each reference outing is affected (R6).

Usage: uv run python scripts/compare_scenario.py scenarios/s1-remove-ks-1135.json [--outings outings]
       [--db data/lwd.sqlite] [--feed-id ID] [--explain [--question "..."] [--lang en]]

For each outing file, the engine checks the outing on the published timetable and on the changed one, and labels
the effect improved, worsened, unchanged or unresolved. Prints JSON, a blank line, then one plain line per outing.
The change is applied in memory to the loaded timetable; the database is never changed. Exits 0 whatever the
labels; exits 2 only when the command cannot run. This script only connects the data layer and the engine.

--explain adds the planner explanation (P1, Tier 2) through the AI settings in the environment or .env (D-45), as
for scripts/explain_outing.py; without them, or if the answer cannot be checked, a fixed summary is shown.
"""

from __future__ import annotations

import argparse
import json
import os
import sys
from contextlib import closing
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))

from lwd.data.outings import list_outings, load_scenario
from lwd.data.timetable import feed_ids, load_day, load_trips, open_database
from lwd.engine.inputs import validate_outing
from lwd.engine.journey import check_outing
from lwd.engine.scenarios import apply_changes, compare, validate_scenario
from lwd.explain import client_from_env, explain_comparison, read_env_file


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("scenario")
    parser.add_argument("--outings", default=str(ROOT / "outings"))
    parser.add_argument("--db", default=str(ROOT / "data" / "lwd.sqlite"))
    parser.add_argument("--feed-id")
    parser.add_argument("--explain", action="store_true")
    parser.add_argument("--question")
    parser.add_argument("--lang", default="ja", choices=["ja", "en"])
    args = parser.parse_args(argv)
    try:
        scenario = validate_scenario(load_scenario(args.scenario))
        outings = [validate_outing(o) for o in list_outings(args.outings)]
        with closing(open_database(args.db)) as conn:
            ids = feed_ids(conn)
            feed_id = args.feed_id or (ids[0] if len(ids) == 1 else None)
            if feed_id is None:
                raise ValueError(f"The database has {len(ids)} feeds; choose one with --feed-id.")
            trips = load_trips(conn, feed_id)
            checked, stops = [], set()
            for o in outings:
                day = load_day(conn, feed_id, date.fromisoformat(o["date"]))
                stops |= day.stop_names
                checked.append((o["outing_id"], check_outing(o, day),
                                check_outing(o, apply_changes(day, scenario["changes"], trips))))
    except (OSError, ValueError, json.JSONDecodeError) as exc:
        print(f"Cannot compare: {exc}", file=sys.stderr)
        return 2
    comparison = compare(scenario, checked)
    print(json.dumps(comparison, ensure_ascii=False, indent=2))
    print()
    print(f"Scenario: {scenario['title']}")
    for r in comparison["outings"]:
        print(f"  {r['outing_id']:8} {r['label']:10} {r['why']}")
    print("  " + ", ".join(f"{k} {v}" for k, v in comparison["counts"].items()))
    if args.explain:
        settings = {**read_env_file(ROOT / ".env"), **{k: v for k, v in os.environ.items() if k.startswith("LWD_AI_")}}
        ai, why = client_from_env(settings)
        e = explain_comparison(comparison, ai, question=args.question, lang=args.lang, known_stops=stops)
        if ai is None:
            e["ai_problem"] = f"no AI configured ({why})"
        print()
        print(f"Explanation source: {e['source']}" + (f"  ({e['ai_problem']})" if e["ai_problem"] else ""))
        print(e["text"])
        if e["uncertain"]:
            print("Uncertain: " + "; ".join(e["uncertain"]))
        if e["cited_fields"]:
            print("Cited: " + ", ".join(e["cited_fields"]))
    return 0


if __name__ == "__main__":
    # JSON and Japanese place names must survive Windows pipes/redirection too.
    sys.stdout.reconfigure(encoding="utf-8")
    sys.stderr.reconfigure(encoding="utf-8")
    sys.exit(main())
