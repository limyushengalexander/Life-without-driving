"""Check one outing from a file against the published timetable, and print the result.

Usage: uv run python scripts/check_outing.py outings/hc-001.json [--db data/lwd.sqlite] [--feed-id ID] [--romaji]

Prints the result JSON (build-brief shape), a blank line, then a few plain lines. With --romaji (for the English-
speaking class demo), stop names in the plain lines also get their romanized official reading, e.g.
'Minorigaoka 3 bangai (みのりが丘３番街)'. Off by default. Any result exits 0, including
no_suitable_journey and unable_to_determine: a result is not an error. Exits 2 only when the command cannot run.
This script only connects the data layer and the engine; it does not read storage itself.
"""

from __future__ import annotations

import argparse
import json
import sys
from datetime import date
from pathlib import Path

from lwd.data.outings import load_outing
from lwd.data.timetable import feed_ids, load_day, open_database, stop_readings
from lwd.engine.journey import check_outing
from lwd.text.romaji import relabel

ROOT = Path(__file__).resolve().parent.parent


def fail(message: str) -> int:
    print(message, file=sys.stderr)
    return 2


def plain_lines(r: dict, readings: dict[str, str]) -> list[str]:
    def leg(x):
        return f"{x['depart']} -> {x['arrive']} (trip {x['trip_id']})" if x else "none"

    out = r["outward"]
    back = r["return"]

    activity = f"{r['activity']['start']} -> {r['activity']['end']}" if r["activity"] else "none"
    a = r["assumptions"]
    return [
        f"Status:      {r['status']} ({r['reason_code']})",
        f"Reason:      {relabel(r['reason'], readings)}",
        f"Leave home:  {out['leave_home'] if out else 'none'}",
        f"Outward:     {leg(out)}",
        f"Activity:    {activity}",
        f"Return:      {leg(back)}",
        f"Home:        {back['home'] if back else 'none'}",
        f"Assumptions: walking {a['walk_home_min']} min at home, {a['walk_dest_min']} min at the destination "
        "(each way; given, not calculated), direct buses only",
        f"Data:        {r['data_version']}",
    ]


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("outing", help="outing file (JSON)")
    parser.add_argument("--db", default=str(ROOT / "data" / "lwd.sqlite"))
    parser.add_argument("--feed-id", help="needed only when the database holds more than one feed")
    parser.add_argument("--romaji", action="store_true", help="show romanized stop readings (class demo)")
    args = parser.parse_args(argv)

    try:
        outing = load_outing(args.outing)
    except (OSError, ValueError) as e:
        return fail(f"Cannot read the outing file: {e}")

    try:
        conn = open_database(args.db)
    except FileNotFoundError as e:
        return fail(str(e))

    with conn:
        feeds = feed_ids(conn)
        if args.feed_id:
            if args.feed_id not in feeds:
                return fail(f"Feed {args.feed_id} is not in the database. Feeds: {', '.join(feeds) or 'none'}")
            feed_id = args.feed_id
        elif len(feeds) == 1:
            feed_id = feeds[0]
        else:
            return fail(f"The database holds {len(feeds)} feeds; choose one with --feed-id: {', '.join(feeds)}")

        day = load_day(conn, feed_id, date.fromisoformat(outing["date"]))
        readings = stop_readings(conn, feed_id) if args.romaji else {}
    result = check_outing(outing, day)

    print(json.dumps(result, ensure_ascii=False, indent=2))
    print()
    print("\n".join(plain_lines(result, readings)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
