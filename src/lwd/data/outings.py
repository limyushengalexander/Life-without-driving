"""Read an outing from a JSON file (R2 format). Part of the data layer.

An outing file may also have an "about" field: who the outing is for, why each value was chosen, and the
hand-checked result. The engine ignores it.
"""

from __future__ import annotations

import json
from pathlib import Path

REQUIRED = ("outing_id", "date", "origin", "destinations", "earliest_departure", "return_deadline")


def load_outing(path: Path | str) -> dict:
    outing = json.loads(Path(path).read_text(encoding="utf-8"))
    missing = [key for key in REQUIRED if key not in outing]
    if missing:
        raise ValueError(f"{path}: missing {', '.join(missing)}")
    return outing


def list_outings(folder: Path | str) -> list[dict]:
    """Every outing file in a folder, in file-name order."""
    return [load_outing(p) for p in sorted(Path(folder).glob("*.json"))]


def load_scenario(path: Path | str) -> dict:
    """One timetable-change scenario file (R6). The engine checks its shape (lwd.engine.scenarios)."""
    return json.loads(Path(path).read_text(encoding="utf-8"))


def load_fictional_checks(path: Path | str) -> list[dict]:
    """The fictional resident checks for R9 (fictional/checks.json): each {"check_id", "fictional", "area",
    "purpose", "outing"}. Refuses a file whose records are not all marked fictional."""
    records = json.loads(Path(path).read_text(encoding="utf-8"))["checks"]
    for r in records:
        if r.get("fictional") is not True:
            raise ValueError(f"{r.get('check_id')}: not marked fictional")
    return records
