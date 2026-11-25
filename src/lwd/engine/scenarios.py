"""R6: apply a predefined timetable change to one day's timetable, and classify the effect on an outing.

The engine never touches the database: changes are applied to a copy of a loaded DayTimetable, and the data layer
supplies every trip of the feed (load_trips) so a trip that does not run that day can be copied in.

Scenario file (scenarios/*.json):
  scenario_id, title, changes, and optional description, source, expected_effects, expected_check.
Changes:
  {"op": "remove_trip", "trip_id": ...}
  {"op": "shift_trip", "trip_id": ..., "minutes": n}             every stop moves by n minutes (may be negative)
  {"op": "add_copy", "trip_id": ..., "new_trip_id": ..., "minutes": n, "on": ["saturday", ...]}
      a copy of the trip, shifted by n minutes, runs on the given weekdays, only on days that have some service
      (so not on a holiday with no buses). The copy keeps the original's route, stops and fares.
A change to a trip that does not run that day does nothing that day; a trip_id unknown to the feed is an error.
"""

from __future__ import annotations

from copy import copy
from dataclasses import replace

from lwd.data.timetable import DayTimetable, StopTime, Trip

WEEKDAYS = ("monday", "tuesday", "wednesday", "thursday", "friday", "saturday", "sunday")
LABELS = ("improved", "worsened", "unchanged", "unresolved")


def _whole(value, field: str) -> int:
    if isinstance(value, bool) or not isinstance(value, int):
        raise ValueError(f"{field} must be a whole number of minutes.")
    return value


def validate_scenario(scenario: dict) -> dict:
    """Check the shape of a scenario; raise ValueError naming the problem."""
    if not isinstance(scenario, dict):
        raise ValueError("A scenario must be an object.")
    for field in ("scenario_id", "title"):
        if not isinstance(scenario.get(field), str) or not scenario[field].strip():
            raise ValueError(f"Scenario {field} must be a nonempty string.")
    changes = scenario.get("changes")
    if not isinstance(changes, list) or not changes:
        raise ValueError("Scenario changes must be a nonempty list.")
    for i, c in enumerate(changes):
        where = f"change {i + 1}"
        if not isinstance(c, dict) or c.get("op") not in ("remove_trip", "shift_trip", "add_copy"):
            raise ValueError(f"{where}: op must be remove_trip, shift_trip or add_copy.")
        if not isinstance(c.get("trip_id"), str) or not c["trip_id"]:
            raise ValueError(f"{where}: trip_id is required.")
        if c["op"] in ("shift_trip", "add_copy"):
            _whole(c.get("minutes"), f"{where}: minutes")
        if c["op"] == "add_copy":
            if not isinstance(c.get("new_trip_id"), str) or not c["new_trip_id"]:
                raise ValueError(f"{where}: new_trip_id is required.")
            on = c.get("on")
            if not isinstance(on, list) or not on or any(d not in WEEKDAYS for d in on):
                raise ValueError(f"{where}: on must list weekdays, for example [\"saturday\"].")
    labels = scenario.get("expected_effects", {})
    for case_id, effect in labels.items():
        if not isinstance(effect, dict) or effect.get("label") not in LABELS:
            raise ValueError(f"expected_effects {case_id}: label must be one of {', '.join(LABELS)}.")
    return scenario


def _shifted(trip: Trip, minutes: int, trip_id: str | None = None) -> Trip:
    def move(t):
        return None if t is None else t + minutes
    stops = tuple(StopTime(s.seq, s.stop_id, s.stop_name, move(s.arrival_min), move(s.departure_min)) for s in trip.stops)
    return Trip(trip_id or trip.trip_id, trip.route_id, stops)


def apply_changes(day: DayTimetable, changes: list[dict], all_trips: dict[str, Trip]) -> DayTimetable:
    """A new DayTimetable with the changes applied; the given day is not modified."""
    trips = list(day.trips)
    weekday = WEEKDAYS[day.day.weekday()]
    has_service = bool(day.trips)
    for c in changes:
        if c["trip_id"] not in all_trips:
            raise ValueError(f"Trip {c['trip_id']} is not in the timetable data.")
        if c["op"] == "remove_trip":
            trips = [t for t in trips if t.trip_id != c["trip_id"]]
        elif c["op"] == "shift_trip":
            trips = [_shifted(t, c["minutes"]) if t.trip_id == c["trip_id"] else t for t in trips]
        elif c["op"] == "add_copy":
            if has_service and day.in_valid_dates and weekday in c["on"]:
                trips.append(_shifted(all_trips[c["trip_id"]], c["minutes"], c["new_trip_id"]))
    names = set(day.stop_names) | {s.stop_name for t in trips for s in t.stops}
    return replace(day, trips=trips, stop_names=names, stop_points=copy(day.stop_points),
                   route_fares=copy(day.route_fares), day_passes=list(day.day_passes))


def _summary(result: dict) -> str:
    if result["status"] == "works_by_timetable":
        return f"works, home {result['return']['home']}"
    return f"{result['status']} ({result['reason_code']})"


def _minutes(hhmm: str) -> int:
    h, m = hhmm.split(":")
    return int(h) * 60 + int(m)


def classify(before: dict, after: dict) -> tuple[str, str]:
    """(label, why) for one outing, comparing the result without the change (before) and with it (after)."""
    why = f"before: {_summary(before)}; after: {_summary(after)}"
    if "unable_to_determine" in (before["status"], after["status"]):
        return "unresolved", why
    works_before = before["status"] == "works_by_timetable"
    works_after = after["status"] == "works_by_timetable"
    if works_before != works_after:
        return ("improved" if works_after else "worsened"), why
    if not works_before:
        return "unchanged", why
    # Both work: getting home earlier is better; at the same home time, leaving home later is better.
    key_before = (_minutes(before["return"]["home"]), -_minutes(before["outward"]["leave_home"]))
    key_after = (_minutes(after["return"]["home"]), -_minutes(after["outward"]["leave_home"]))
    if key_after < key_before:
        return "improved", why
    if key_after > key_before:
        return "worsened", why
    return "unchanged", why


def compare(scenario: dict, checked: list[tuple[str, dict, dict]]) -> dict:
    """The comparison for one scenario from (outing_id, before, after) results: a label and reason per outing, and
    the counts per label. Shared by the command and the planner explanation (P1)."""
    rows = []
    for outing_id, before, after in checked:
        label, why = classify(before, after)
        rows.append({"outing_id": outing_id, "label": label, "why": why, "before": before, "after": after})
    counts = {label: sum(r["label"] == label for r in rows) for label in LABELS}
    return {"scenario_id": scenario["scenario_id"], "title": scenario["title"], "counts": counts, "outings": rows}
