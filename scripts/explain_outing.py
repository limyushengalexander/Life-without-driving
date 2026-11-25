"""Check one outing and explain the result in plain language (R8a), or answer a question about it (R8c).

Usage: uv run --extra ai python scripts/explain_outing.py outings/tc-001.json [--question "..."] [--lang en]
       [--db data/lwd.sqlite] [--feed-id ID]

The AI settings come from the environment or the project's .env (LWD_AI_API_KEY, LWD_AI_BASE_URL, LWD_AI_MODEL;
D-45). Without them, or if the AI fails or its answer cannot be checked against the result, the fixed sentence is
shown instead (R8b) and the reason is printed. The key is never printed. Exits 2 only when the command cannot run.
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

from lwd.data.outings import load_outing
from lwd.data.timetable import feed_ids, load_day, open_database
from lwd.engine.inputs import validate_outing
from lwd.engine.journey import check_outing
from lwd.explain import client_from_env, explain, read_env_file


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("outing")
    parser.add_argument("--question")
    parser.add_argument("--lang", default="ja", choices=["ja", "en"])
    parser.add_argument("--db", default=str(ROOT / "data" / "lwd.sqlite"))
    parser.add_argument("--feed-id")
    args = parser.parse_args(argv)
    try:
        outing = validate_outing(load_outing(args.outing))
        with closing(open_database(args.db)) as conn:
            ids = feed_ids(conn)
            feed_id = args.feed_id or (ids[0] if len(ids) == 1 else None)
            if feed_id is None:
                raise ValueError(f"The database has {len(ids)} feeds; choose one with --feed-id.")
            day = load_day(conn, feed_id, date.fromisoformat(outing["date"]))
    except (OSError, ValueError, json.JSONDecodeError) as exc:
        print(f"Cannot run: {exc}", file=sys.stderr)
        return 2
    result = check_outing(outing, day)
    settings = {**read_env_file(ROOT / ".env"), **{k: v for k, v in os.environ.items() if k.startswith("LWD_AI_")}}
    ai, why = client_from_env(settings)
    e = explain(outing, result, ai, question=args.question, lang=args.lang, known_stops=day.stop_names)
    if ai is None:
        e["ai_problem"] = f"no AI configured ({why})"
    print(f"Status: {result['status']} / {result['reason_code']}")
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
