"""Make the fictional resident checks for R9 (fictional/checks.json), by a fixed, documented procedure.

Usage: uv run python scripts/make_fictional_checks.py [--n 120] [--seed 20261125] [--out fictional/checks.json]

No real person or real request is behind any record. Each record is drawn with Python's random.Random(seed):
an area, then an origin stop in that area; a purpose, then a destination stop for that purpose; a date from
2026-11-26 to 2026-12-31 (any day, so some fall on days without service); a time band, then an earliest departure
in it. The activity length and the return deadline follow from the purpose and the departure. Areas are assigned
from the place names in the stop names. The same seed always gives the same file.
"""

from __future__ import annotations

import argparse
import json
import random
import sys
from datetime import date, timedelta
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

ORIGINS = {
    "秋間": ["秋間公民館前", "秋間団地", "秋間小前"],
    "みのりが丘": ["みのりが丘３番街", "みのりが丘４番街", "みのりが丘集会所前"],
    "遠丸・城下": ["遠丸団地", "城下橋", "小間入口"],
    "原市": ["原市団地", "原市小前", "原市四丁目"],
    "磯部": ["磯部公民館", "磯部幼稚園", "下磯部さざんかタウン"],
    "松井田": ["松井田四つ角", "西松井田駅", "郷原東"],
}
DESTINATIONS = {
    "hospital": ["碓氷病院前", "須藤病院前", "松井田病院入口"],
    "shopping": ["ベイシアモール入口"],
    "office": ["市役所入口"],
    "leisure": ["磯部温泉"],
}
ACTIVITY_MIN = {"hospital": 90, "shopping": 60, "office": 45, "leisure": 120}
DEPARTURES = {"morning": ["07:30", "08:30", "09:00"], "midday": ["10:30", "11:30", "13:00"],
              "afternoon": ["14:00", "15:00", "16:00"], "evening": ["18:00"]}
FIRST_DAY, DAYS = date(2026, 11, 26), 36
HOURS_UNTIL_HOME = 5
PROCEDURE = __doc__.split("\n\n", 2)[2].strip()


def make(n: int, seed: int) -> list[dict]:
    rng = random.Random(seed)
    records = []
    for i in range(1, n + 1):
        area = rng.choice(list(ORIGINS))
        purpose = rng.choice(list(DESTINATIONS))
        band = rng.choice(list(DEPARTURES))
        dep = rng.choice(DEPARTURES[band])
        h, m = map(int, dep.split(":"))
        deadline = f"{min(h + HOURS_UNTIL_HOME, 21):02d}:{m:02d}"
        day = FIRST_DAY + timedelta(days=rng.randrange(DAYS))
        cid = f"fc-{i:03d}"
        records.append({"check_id": cid, "fictional": True, "area": area, "purpose": purpose, "outing": {
            "outing_id": cid, "date": day.isoformat(), "origin": rng.choice(ORIGINS[area]),
            "destinations": [{"stop": rng.choice(DESTINATIONS[purpose]), "activity_min": ACTIVITY_MIN[purpose]}],
            "earliest_departure": dep, "return_deadline": deadline,
            "walk_home_min": 5, "walk_dest_min": 0, "max_transfers": 1}})
    return records


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--n", type=int, default=120)
    parser.add_argument("--seed", type=int, default=20261125)
    parser.add_argument("--out", default=str(ROOT / "fictional" / "checks.json"))
    args = parser.parse_args(argv)
    out = Path(args.out)
    out.parent.mkdir(parents=True, exist_ok=True)
    data = {"about": "Fictional resident checks for the planner's grouped view (R9). Demonstration data: no real "
                     "person or request is behind any record.",
            "procedure": PROCEDURE, "seed": args.seed, "n": args.n,
            "made_by": "scripts/make_fictional_checks.py", "checks": make(args.n, args.seed)}
    out.write_text(json.dumps(data, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(f"Wrote {args.n} fictional checks to {out}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
