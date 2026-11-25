"""R9a and R9b: grouped counts of fictional resident checks for the planner.

Input: one row per checked fictional outing, {"check_id", "area", "purpose", "earliest_departure", "status"}
(the caller runs the engine on each outing). Output: counts per group, by area, time band and/or purpose, with the
number of each result. Labelled as checks of fictional outings, not residents (R9a, R20). A group with fewer than
k checks is left out entirely; only the number of hidden groups is given, and the totals cover the shown groups
only, so a hidden group's size cannot be worked out (R9b; k = 5, D-48).
"""

from __future__ import annotations

AREAS = ("秋間", "みのりが丘", "遠丸・城下", "原市", "磯部", "松井田")
PURPOSES = ("hospital", "shopping", "office", "leisure")
TIME_BANDS = ("morning", "midday", "afternoon", "evening")
STATUSES = ("works_by_timetable", "no_suitable_journey", "unable_to_determine")
DIMENSIONS = {"area": AREAS, "purpose": PURPOSES, "time_band": TIME_BANDS}
LABEL = ("Counts of checks of fictional outings (demonstration data), not residents: one row is one check. "
         "Results are by the published timetable.")


def time_band(hhmm: str) -> str:
    """morning before 10:00, midday 10:00-13:59, afternoon 14:00-17:59, evening from 18:00 (earliest departure)."""
    h, m = map(int, hhmm.split(":"))
    minutes = h * 60 + m
    if minutes < 10 * 60:
        return "morning"
    if minutes < 14 * 60:
        return "midday"
    if minutes < 18 * 60:
        return "afternoon"
    return "evening"


def group_checks(rows: list[dict], by: tuple = ("area",), k: int = 5) -> dict:
    if not by or any(d not in DIMENSIONS for d in by) or len(set(by)) != len(by):
        raise ValueError(f"by must be one or more of {', '.join(DIMENSIONS)}")
    if not isinstance(k, int) or k < 1:
        raise ValueError("k must be a whole number of at least 1")
    groups: dict[tuple, dict] = {}
    for row in rows:
        values = {"area": row["area"], "purpose": row["purpose"], "time_band": time_band(row["earliest_departure"])}
        key = tuple(values[d] for d in by)
        g = groups.setdefault(key, {**{d: values[d] for d in by}, "checks": 0, **{s: 0 for s in STATUSES}})
        g["checks"] += 1
        g[row["status"]] += 1
    order = lambda key: tuple(DIMENSIONS[d].index(v) if v in DIMENSIONS[d] else len(DIMENSIONS[d])
                              for d, v in zip(by, key))
    shown = [groups[key] for key in sorted(groups, key=order) if groups[key]["checks"] >= k]
    return {"label": LABEL, "by": list(by), "k": k, "groups": shown,
            "hidden_groups": len(groups) - len(shown), "shown_checks": sum(g["checks"] for g in shown)}
