"""R3/R4: check one outing against one day's timetable.

The engine calculates; it never reads the database. It works on a DayTimetable from the data layer.
First version: direct buses only (no transfers). Walking is given, not calculated, as two numbers of minutes:
walk_home_min (home <-> start stop) and walk_dest_min (destination stop <-> destination). Each is used going and
coming back, since it is the same path in reverse.
"""

from __future__ import annotations

from typing import Optional

from lwd.data.timetable import DayTimetable, Trip


def _hhmm(minutes: int) -> str:
    return f"{minutes // 60:02d}:{minutes % 60:02d}"


def _parse_hhmm(value: str) -> int:
    h, m = value.split(":")[:2]
    return int(h) * 60 + int(m)


def _legs(trips: list[Trip], board_name: str, alight_name: str):
    """Every (trip, depart, arrive) where a trip stops at board_name and later at alight_name.

    depart or arrive is None when the time is missing in the data. Loop routes can pass a stop twice, so every
    boarding position is tried against every later alighting position.
    """
    for trip in trips:
        for i, a in enumerate(trip.stops):
            if a.stop_name != board_name:
                continue
            for b in trip.stops[i + 1 :]:
                if b.stop_name == alight_name:
                    depart = a.departure_min if a.departure_min is not None else a.arrival_min
                    arrive = b.arrival_min if b.arrival_min is not None else b.departure_min
                    yield trip, depart, arrive


def _earliest(trips, board, alight, not_before: int, arrive_by: Optional[int] = None):
    """Earliest-arriving leg departing at or after not_before.

    Returns (best, flags): best is (trip, depart, arrive) or None. flags describe what else was seen, so the
    caller can give the right reason when nothing fits.
    """
    best = None
    flags = {"any": False, "missing_time": False, "too_early": False, "too_late": False}
    for trip, depart, arrive in _legs(trips, board, alight):
        flags["any"] = True
        if depart is None or arrive is None:
            flags["missing_time"] = True
            continue
        if depart < not_before:
            flags["too_early"] = True
            continue
        if arrive_by is not None and arrive > arrive_by:
            flags["too_late"] = True
            continue
        if best is None or arrive < best[2] or (arrive == best[2] and depart > best[1]):
            best = (trip, depart, arrive)
    return best, flags


def check_outing(outing: dict, day: DayTimetable) -> dict:
    dest = outing["destinations"][0]  # the class version uses one destination
    origin, stop, activity = outing["origin"], dest["stop"], int(dest["activity_min"])
    walk_home = outing.get("walk_home_min", 0)
    walk_dest = outing.get("walk_dest_min", 0)
    transfers = outing.get("max_transfers", 0)

    result = {
        "outing_id": outing["outing_id"],
        "status": None,
        "reason_code": None,
        "reason": None,
        "outward": None,
        "activity": None,
        "return": None,
        "assumptions": {"walk_home_min": walk_home, "walk_dest_min": walk_dest, "max_transfers": transfers},
        "data_version": day.data_version,
    }

    def done(status, code, reason):
        result.update(status=status, reason_code=code, reason=reason)
        return result

    # Inputs this version cannot honour are refused, never silently ignored.
    if transfers != 0:
        return done("unable_to_determine", "unsupported_input", "Transfers are not supported yet (max_transfers must be 0).")
    for old in ("max_walk_min", "walk_min"):
        if outing.get(old, 0) != 0:
            return done("unable_to_determine", "unsupported_input",
                        f"{old} is no longer used; give the walking times as walk_home_min and walk_dest_min.")
    for field, value in (("walk_home_min", walk_home), ("walk_dest_min", walk_dest)):
        if not isinstance(value, int) or isinstance(value, bool) or value < 0:
            return done("unable_to_determine", "unsupported_input",
                        f"{field} must be a whole number of minutes, 0 or more.")

    if not day.in_valid_dates:
        return done("unable_to_determine", "date_outside_timetable",
                    f"{day.day.isoformat()} is outside the dates this timetable is valid for.")
    for name in (origin, stop):
        if name not in day.stop_names:
            return done("unable_to_determine", "unknown_stop", f"The stop '{name}' is not in the timetable.")
    if not day.trips:
        return done("no_suitable_journey", "no_service_on_date", f"No bus runs on {day.day.isoformat()}.")

    # Outward
    out, f_out = _earliest(day.trips, origin, stop, _parse_hhmm(outing["earliest_departure"]) + walk_home)
    if out is None:
        if f_out["missing_time"]:
            return done("unable_to_determine", "missing_time",
                        f"A bus from {origin} to {stop} has no time in the data.")
        walking = f" with {walk_home} minutes' walk to the stop" if walk_home else ""
        return done("no_suitable_journey", "no_outward_trip",
                    f"No direct bus goes from {origin} to {stop} after {outing['earliest_departure']}{walking}.")
    trip, depart, arrive = out
    result["outward"] = {"trip_id": trip.trip_id, "leave_home": _hhmm(depart - walk_home), "depart": _hhmm(depart),
                         "arrive": _hhmm(arrive)}

    # Activity: starts after walking from the stop
    start = arrive + walk_dest
    end = start + activity
    result["activity"] = {"start": _hhmm(start), "end": _hhmm(end)}

    # Return: walk back to the stop, and be home (after walking) by the deadline
    deadline = _parse_hhmm(outing["return_deadline"])
    back, f_back = _earliest(day.trips, stop, origin, end + walk_dest, arrive_by=deadline - walk_home)
    if back is not None:
        trip, depart, arrive_stop = back
        result["return"] = {"trip_id": trip.trip_id, "depart": _hhmm(depart), "arrive": _hhmm(arrive_stop),
                            "home": _hhmm(arrive_stop + walk_home)}
        walking = (f" (walking {walk_home} minutes at home, {walk_dest} at {stop})"
                   if walk_home or walk_dest else "")
        return done("works_by_timetable", "ok",
                    f"The {result['outward']['depart']} bus from {origin} "
                    f"reaches {stop} at {result['outward']['arrive']}. After {activity} minutes there, the "
                    f"{result['return']['depart']} bus gets back to {origin} at {result['return']['arrive']}; "
                    f"home at {result['return']['home']}, before {outing['return_deadline']}{walking}.")
    if f_back["missing_time"]:
        return done("unable_to_determine", "missing_time",
                    f"A bus from {stop} back to {origin} has no time in the data.")
    if f_back["too_late"]:
        walking = f" (with {walk_home} minutes' walk home)" if walk_home else ""
        return done("no_suitable_journey", "return_after_deadline",
                    f"A bus back leaves after {_hhmm(end + walk_dest)}, but it gets home after "
                    f"{outing['return_deadline']}{walking}.")
    if f_back["too_early"]:
        return done("no_suitable_journey", "return_after_last_departure",
                    f"{stop} is reached at {_hhmm(arrive)} and the activity ends at {_hhmm(end)}, "
                    f"but the last bus back leaves before {_hhmm(end + walk_dest)}.")
    return done("no_suitable_journey", "no_return_trip", f"No direct bus goes from {stop} back to {origin} that day.")
