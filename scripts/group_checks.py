"""Check every fictional resident outing and show the planner grouped counts (R9a), hiding small groups (R9b).

Usage: uv run python scripts/group_checks.py [--by area] [--by purpose] [--by time_band] [--k 5]
       [--checks fictional/checks.json] [--db data/lwd.sqlite] [--feed-id ID]

Prints JSON, a blank line, then a plain table. Several --by give combined groups. Exits 2 when it cannot run.
This script only connects the data layer and the engine.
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

from lwd.data.outings import load_fictional_checks
from lwd.data.timetable import feed_ids, load_day, open_database
from lwd.engine.groups import STATUSES, group_checks
from lwd.engine.inputs import validate_outing
from lwd.engine.journey import check_outing


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--by", action="append", choices=["area", "purpose", "time_band"])
    parser.add_argument("--k", type=int, default=5)
    parser.add_argument("--checks", default=str(ROOT / "fictional" / "checks.json"))
    parser.add_argument("--db", default=str(ROOT / "data" / "lwd.sqlite"))
    parser.add_argument("--feed-id")
    args = parser.parse_args(argv)
    try:
        records = load_fictional_checks(args.checks)
        with closing(open_database(args.db)) as conn:
            ids = feed_ids(conn)
            feed_id = args.feed_id or (ids[0] if len(ids) == 1 else None)
            if feed_id is None:
                raise ValueError(f"The database has {len(ids)} feeds; choose one with --feed-id.")
            days, rows = {}, []
            for r in records:
                o = validate_outing(r["outing"])
                if o["date"] not in days:
                    days[o["date"]] = load_day(conn, feed_id, date.fromisoformat(o["date"]))
                rows.append({"check_id": r["check_id"], "area": r["area"], "purpose": r["purpose"],
                             "earliest_departure": o["earliest_departure"],
                             "status": check_outing(o, days[o["date"]])["status"]})
        grouped = group_checks(rows, by=tuple(args.by or ["area"]), k=args.k)
    except (OSError, ValueError, KeyError, json.JSONDecodeError) as exc:
        print(f"Cannot group: {exc}", file=sys.stderr)
        return 2
    print(json.dumps(grouped, ensure_ascii=False, indent=2))
    print()
    print(grouped["label"])
    for g in grouped["groups"]:
        name = " / ".join(str(g[d]) for d in grouped["by"])
        print(f"  {name:24} checks {g['checks']:3}  " + "  ".join(f"{s} {g[s]}" for s in STATUSES))
    print(f"  groups with fewer than {grouped['k']} checks not shown: {grouped['hidden_groups']}")
    return 0


if __name__ == "__main__":
    # JSON and Japanese place names must survive Windows pipes/redirection too.
    sys.stdout.reconfigure(encoding="utf-8")
    sys.stderr.reconfigure(encoding="utf-8")
    sys.exit(main())
