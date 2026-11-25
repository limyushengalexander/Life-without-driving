"""Apply one timetable change (scenario) and show how each reference outing is affected (R6).

Usage: uv run python scripts/compare_scenario.py scenarios/s1-remove-ks-1135.json [--outings outings]
       [--db data/lwd.sqlite] [--feed-id ID]

For each outing file, the engine checks the outing on the published timetable and on the changed one, and labels
the effect improved, worsened, unchanged or unresolved. Prints JSON, a blank line, then one plain line per outing.
The change is applied in memory to the loaded timetable; the database is never changed. Exits 0 whatever the
labels; exits 2 only when the command cannot run. This script only connects the data layer and the engine.
"""

from __future__ import annotations

import argparse
import json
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
from lwd.engine.scenarios import apply_changes, classify, validate_scenario


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("scenario")
    parser.add_argument("--outings", default=str(ROOT / "outings"))
    parser.add_argument("--db", default=str(ROOT / "data" / "lwd.sqlite"))
    parser.add_argument("--feed-id")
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
            rows = []
            for o in outings:
                day = load_day(conn, feed_id, date.fromisoformat(o["date"]))
                before = check_outing(o, day)
                after = check_outing(o, apply_changes(day, scenario["changes"], trips))
                label, why = classify(before, after)
                rows.append({"outing_id": o["outing_id"], "label": label, "why": why,
                             "before": before, "after": after})
    except (OSError, ValueError, json.JSONDecodeError) as exc:
        print(f"Cannot compare: {exc}", file=sys.stderr)
        return 2
    counts = {label: sum(r["label"] == label for r in rows) for label in ("improved", "worsened", "unchanged", "unresolved")}
    print(json.dumps({"scenario_id": scenario["scenario_id"], "title": scenario["title"], "counts": counts,
                      "outings": rows}, ensure_ascii=False, indent=2))
    print()
    print(f"Scenario: {scenario['title']}")
    for r in rows:
        print(f"  {r['outing_id']:8} {r['label']:10} {r['why']}")
    print("  " + ", ".join(f"{k} {v}" for k, v in counts.items()))
    return 0


if __name__ == "__main__":
    sys.exit(main())
