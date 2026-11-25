"""The planner asks the AI a question about the stored baseline (P2), optionally with the grouped fictional checks.

Usage: uv run --extra ai python scripts/ask_planner.py --question "..." [--groups area] [--lang en]
       [--store data/app.sqlite] [--db data/lwd.sqlite] [--feed-id ID]

Reads the latest stored baseline (scripts/prepare_demo.py writes it). With --groups, the fictional checks are
checked and grouped as by scripts/group_checks.py (k = 5) and given to the AI too. AI settings as for
scripts/explain_outing.py (D-45); without them, or if the answer cannot be checked, a fixed summary is shown.
Exits 2 when it cannot run.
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

from lwd.data.baseline import read_baseline
from lwd.data.outings import load_fictional_checks
from lwd.data.timetable import feed_ids, load_day, open_database
from lwd.engine.groups import group_checks
from lwd.engine.inputs import validate_outing
from lwd.engine.journey import check_outing
from lwd.explain import client_from_env, explain_baseline, read_env_file


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--question", required=True)
    parser.add_argument("--groups", action="append", choices=["area", "purpose", "time_band"])
    parser.add_argument("--lang", default="ja", choices=["ja", "en"])
    parser.add_argument("--store", default=str(ROOT / "data" / "app.sqlite"))
    parser.add_argument("--db", default=str(ROOT / "data" / "lwd.sqlite"))
    parser.add_argument("--checks", default=str(ROOT / "fictional" / "checks.json"))
    parser.add_argument("--feed-id")
    args = parser.parse_args(argv)
    try:
        snapshot = read_baseline(args.store)
        if snapshot is None:
            raise ValueError(f"no stored baseline in {args.store}; run scripts/prepare_demo.py first")
        with closing(open_database(args.db)) as conn:
            ids = feed_ids(conn)
            feed_id = args.feed_id or (ids[0] if len(ids) == 1 else None)
            if feed_id is None:
                raise ValueError(f"The database has {len(ids)} feeds; choose one with --feed-id.")
            days = {}

            def day(d):
                if d not in days:
                    days[d] = load_day(conn, feed_id, date.fromisoformat(d))
                return days[d]

            for row in snapshot["rows"]:
                day(row["outing"]["date"])
            groups = None
            if args.groups:
                rows = []
                for r in load_fictional_checks(args.checks):
                    o = validate_outing(r["outing"])
                    rows.append({"check_id": r["check_id"], "area": r["area"], "purpose": r["purpose"],
                                 "earliest_departure": o["earliest_departure"],
                                 "status": check_outing(o, day(o["date"]))["status"]})
                groups = group_checks(rows, by=tuple(args.groups), k=5)
            stops = set().union(*(d.stop_names for d in days.values()))
    except (OSError, ValueError, KeyError, json.JSONDecodeError) as exc:
        print(f"Cannot run: {exc}", file=sys.stderr)
        return 2
    settings = {**read_env_file(ROOT / ".env"), **{k: v for k, v in os.environ.items() if k.startswith("LWD_AI_")}}
    ai, why = client_from_env(settings)
    e = explain_baseline(snapshot, ai, question=args.question, groups=groups, lang=args.lang, known_stops=stops)
    if ai is None:
        e["ai_problem"] = f"no AI configured ({why})"
    print(f"Baseline: {snapshot.get('baseline_id')} ({len(snapshot['rows'])} outings)")
    print(f"Source: {e['source']}" + (f"  ({e['ai_problem']})" if e["ai_problem"] else ""))
    print()
    print(e["text"])
    if e["uncertain"]:
        print("\nUncertain: " + "; ".join(e["uncertain"]))
    if e["cited_fields"]:
        print("Cited: " + ", ".join(e["cited_fields"]))
    return 0


if __name__ == "__main__":
    sys.exit(main())
