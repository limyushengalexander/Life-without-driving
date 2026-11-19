"""Validate the documented outings and prepare an immutable planner baseline.

Usage: python scripts/prepare_demo.py [--db data/lwd.sqlite] [--store data/app.sqlite]
                                   [--outings outings] [--feed-id ID]

Run after changing the timetable, outing set or engine contract. This explicit command
calculates the full batch before writing; web requests only read the stored snapshot.
It uses the data layer for all file/database access and never changes account tables.
"""

from __future__ import annotations

import argparse
import json
import sqlite3
import sys
from contextlib import closing
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))

from lwd.data.baseline import feed_metadata, write_baseline
from lwd.data.outings import list_outings
from lwd.data.timetable import feed_ids, load_day, open_database
from lwd.engine.inputs import CONTRACT_VERSION, validate_outing
from lwd.engine.journey import check_outing


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--db", default=str(ROOT / "data" / "lwd.sqlite"))
    parser.add_argument("--store", default=str(ROOT / "data" / "app.sqlite"))
    parser.add_argument("--outings", default=str(ROOT / "outings"))
    parser.add_argument("--feed-id", help="needed when the timetable database holds more than one feed")
    args = parser.parse_args(argv)
    try:
        if Path(args.db).resolve() == Path(args.store).resolve():
            raise ValueError("Use a separate --store for the app; the timetable database must remain unchanged.")
        outings = [validate_outing(outing) for outing in list_outings(args.outings)]
        if not outings:
            raise ValueError(f"No outing JSON files found in {args.outings}.")
        if len({outing["outing_id"] for outing in outings}) != len(outings):
            raise ValueError("The outing set contains duplicate outing_id values.")
        with closing(open_database(args.db)) as conn:
            feeds = feed_ids(conn)
            selected = args.feed_id
            if selected is None:
                if len(feeds) != 1:
                    raise ValueError(f"The database holds {len(feeds)} feeds; choose one with --feed-id.")
                selected = feeds[0]
            if selected not in feeds:
                raise ValueError(f"Unknown feed: {selected}. Available feeds: {', '.join(feeds) or 'none'}.")
            metadata = feed_metadata(conn, selected)
            rows, days = [], {}
            for outing in outings:
                day = outing["date"]
                if day not in days:
                    days[day] = load_day(conn, selected, date.fromisoformat(day))
                result = check_outing(outing, days[day])
                result.update(contract_version=CONTRACT_VERSION, data=metadata)
                rows.append({"outing": outing, "result": result})
        snapshot = write_baseline(args.store, metadata, rows)
    except (OSError, ValueError, TypeError, sqlite3.Error) as exc:
        print(f"Cannot prepare the baseline: {exc}", file=sys.stderr)
        return 2
    print(json.dumps({"baseline_id": snapshot["baseline_id"], "created_at": snapshot["created_at"],
                      "feed_id": selected, "outing_count": len(rows), "store": str(args.store)}, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
