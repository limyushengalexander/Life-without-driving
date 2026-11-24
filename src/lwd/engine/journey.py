"""R3/R4: check one outing against one day's timetable.

The engine calculates; it never reads the database. It works on a DayTimetable from the data layer.
Walking is given, not calculated, as two numbers of minutes: walk_home_min (home <-> start stop) and walk_dest_min
(destination stop <-> destination). Each is used going and coming back, since it is the same path in reverse.

R3a (D-38 to D-42): with max_transfers = 1, a journey may change buses once, at any stop with the same name. A
connection counts when arrival + minimum transfer time <= departure, where the minimum is the walk between the two
poles (straight line at 80 m per minute, rounded up to whole minutes) + 2 minutes. A missing pole location is
reported as unknown, never as 0 m. The journey chosen is the earliest to arrive; among equal arrivals, the latest to
leave. With max_transfers = 0 the result has exactly the shape it had before R3a.

Appointment (D-41, D-42): an optional destination field. The outward journey must reach the stop by the appointment
minus the destination walk, and the activity starts at the later of arrival (+ walk) and the appointment.
"""

from __future__ import annotations

import math
from dataclasses import dataclass, field
from typing import Optional

from lwd.data.timetable import DayTimetable, StopTime, Trip

WALK_M_PER_MIN = 80  # D-39: real-estate advertising code, enforcement rules Art. 9(9)
TRANSFER_MARGIN_MIN = 2  # D-38: OpenTripPlanner's default transfer slack
MAX_TRANSFERS_SUPPORTED = 1
FARE_BASIS = ("Adult cash fare per boarding, as published in the timetable data (fare_attributes and fare_rules); "
              "each change of bus is a new fare unless the data say otherwise.")
FARE_NOTES = (
    "Children and people showing a disability certificate (and a carer) may pay less, for example half; check with "
    "the operator.",
)
NO_DELAY_NOTE = ("Times are as published in the timetable. No delay data are published for these buses, so a "
                 "connection can be missed if a bus runs late.")


def _hhmm(minutes: int) -> str:
    return f"{minutes // 60:02d}:{minutes % 60:02d}"


def _parse_hhmm(value: str) -> int:
    h, m = value.split(":")[:2]
    return int(h) * 60 + int(m)


def _dep(s: StopTime) -> Optional[int]:
    return s.departure_min if s.departure_min is not None else s.arrival_min


def _arr(s: StopTime) -> Optional[int]:
    return s.arrival_min if s.arrival_min is not None else s.departure_min


def _rides(trips: list[Trip], board_name: Optional[str], alight_name: str):
    """Every (trip, board StopTime, alight StopTime) where a trip stops at board_name and later at alight_name.

    board_name None means any boarding stop. Loop routes can pass a stop twice, so every boarding position is tried
    against every later alighting position.
    """
    for trip in trips:
        for i, a in enumerate(trip.stops):
            if board_name is not None and a.stop_name != board_name:
                continue
            for b in trip.stops[i + 1 :]:
                if b.stop_name == alight_name:
                    yield trip, a, b


def _distance_m(p: tuple[float, float], q: tuple[float, float]) -> float:
    """Great-circle (straight-line) distance in metres."""
    lat1, lon1, lat2, lon2 = map(math.radians, (*p, *q))
    h = math.sin((lat2 - lat1) / 2) ** 2 + math.cos(lat1) * math.cos(lat2) * math.sin((lon2 - lon1) / 2) ** 2
    return 2 * 6_371_008.8 * math.asin(math.sqrt(h))


def _walk(day: DayTimetable, from_id: str, to_id: str) -> Optional[tuple[int, int]]:
    """(minutes, metres) between two poles, or None when a location is missing (unknown, never 0 m)."""
    if from_id == to_id:
        return 0, 0
    p, q = day.stop_points.get(from_id), day.stop_points.get(to_id)
    if p is None or q is None:
        return None
    metres = _distance_m(p, q)
    return math.ceil(metres / WALK_M_PER_MIN), round(metres)


@dataclass
class _Leg:
    trip: Trip
    board: StopTime
    alight: StopTime
    depart: int
    arrive: int


@dataclass
class _Journey:
    legs: list[_Leg]
    transfers: list[dict] = field(default_factory=list)

    @property
    def depart(self) -> int:
        return self.legs[0].depart

    @property
    def arrive(self) -> int:
        return self.legs[-1].arrive


def _journeys(day: DayTimetable, board: str, alight: str, max_transfers: int):
    """All journeys from board to alight with up to max_transfers changes, plus what could not be assessed."""
    flags = {"any": False, "missing_time": False, "unknown_walk": False}
    found: list[_Journey] = []
    for trip, a, b in _rides(day.trips, board, alight):
        flags["any"] = True
        if _dep(a) is None or _arr(b) is None:
            flags["missing_time"] = True
            continue
        found.append(_Journey([_Leg(trip, a, b, _dep(a), _arr(b))]))
    if max_transfers < 1:
        return found, flags

    seconds: dict[str, list[tuple[Trip, StopTime, StopTime]]] = {}
    for trip, c, d in _rides(day.trips, None, alight):
        if c.stop_name not in (board, alight):
            seconds.setdefault(c.stop_name, []).append((trip, c, d))
    for trip1 in day.trips:
        for i, a in enumerate(trip1.stops):
            if a.stop_name != board:
                continue
            for b in trip1.stops[i + 1 :]:
                for trip2, c, d in seconds.get(b.stop_name, ()):
                    if trip2.trip_id == trip1.trip_id:
                        continue  # staying on the same bus is the direct journey, not a transfer
                    flags["any"] = True
                    times = (_dep(a), _arr(b), _dep(c), _arr(d))
                    if None in times:
                        flags["missing_time"] = True
                        continue
                    dep1, arr1, dep2, arr2 = times
                    if arr1 + TRANSFER_MARGIN_MIN > dep2:
                        continue  # too short even with no walk at all
                    walk = _walk(day, b.stop_id, c.stop_id)
                    if walk is None:
                        flags["unknown_walk"] = True
                        continue
                    minimum = walk[0] + TRANSFER_MARGIN_MIN
                    if arr1 + minimum > dep2:
                        continue
                    found.append(_Journey(
                        [_Leg(trip1, a, b, dep1, arr1), _Leg(trip2, c, d, dep2, arr2)],
                        [{"stop": b.stop_name, "arrive": _hhmm(arr1), "depart": _hhmm(dep2), "wait_min": dep2 - arr1,
                          "min_transfer_min": minimum, "walk_m": walk[1]}],
                    ))
    return found, flags


def _rank(j: _Journey) -> tuple:
    return j.arrive, -j.depart, -j.legs[-1].depart, len(j.legs)


def _choose(journeys, not_before: int, arrive_by: Optional[int] = None, keep=lambda j: True):
    """Earliest arrival, then latest departure (D-40); then the latest boarding of the last bus, so a loop bus that
    passes the transfer stop twice is boarded the second time rather than ridden round the loop; then fewer legs.
    Flags say why others were left out."""
    best = None
    flags = {"too_early": False, "too_late": False}
    for j in journeys:
        if not keep(j):
            continue
        if j.depart < not_before:
            flags["too_early"] = True
            continue
        if arrive_by is not None and j.arrive > arrive_by:
            flags["too_late"] = True
            continue
        if best is None or _rank(j) < _rank(best):
            best = j
    return best, flags


def _backup(journeys, chosen: _Journey, not_before: int, arrive_by: Optional[int]):
    """The next option if the connection is missed: same first bus, a later second bus (D-38)."""
    if len(chosen.legs) < 2:
        return None
    first, missed = chosen.legs[0], chosen.legs[1]

    def keep(j):
        return (len(j.legs) == 2 and j.legs[0].trip.trip_id == first.trip.trip_id
                and j.legs[0].alight.stop_name == first.alight.stop_name
                and j.legs[1].trip.trip_id != missed.trip.trip_id and j.legs[1].depart >= missed.depart)

    best, _ = _choose(journeys, not_before, None, keep)
    if best is None:
        return None
    return {"depart": _hhmm(best.legs[1].depart), "arrive": _hhmm(best.arrive),
            "in_time": arrive_by is None or best.arrive <= arrive_by, "legs": _leg_dicts(best)}


def _leg_dicts(j: _Journey) -> list[dict]:
    return [{"route_id": leg.trip.route_id, "trip_id": leg.trip.trip_id,
             "board": leg.board.stop_name, "board_stop_id": leg.board.stop_id, "depart": _hhmm(leg.depart),
             "alight": leg.alight.stop_name, "alight_stop_id": leg.alight.stop_id, "arrive": _hhmm(leg.arrive)}
            for leg in j.legs]


def _describe(j: _Journey) -> str:
    parts = [f"the {_hhmm(leg.depart)} bus from {leg.board.stop_name} to {leg.alight.stop_name} "
             f"({_hhmm(leg.arrive)})" for leg in j.legs]
    text = parts[0]
    for t, part in zip(j.transfers, parts[1:]):
        text += f", change at {t['stop']} ({t['wait_min']} minutes' wait), then {part}"
    return text


def _journey_fare(j: _Journey, fares: dict) -> tuple[Optional[int], list[str]]:
    """Sum of the per-boarding fares, or None with the routes whose fare is unknown (never counted as 0)."""
    unknown = [leg.trip.route_id for leg in j.legs if fares.get(leg.trip.route_id) is None]
    if unknown:
        return None, unknown
    return sum(fares[leg.trip.route_id] for leg in j.legs), []


def _fare(out: _Journey, back: _Journey, day: DayTimetable) -> dict:
    """R3c (D-43): fares for the chosen journeys, plus a day pass if one covers every bus used."""
    out_yen, out_unknown = _journey_fare(out, day.route_fares)
    back_yen, back_unknown = _journey_fare(back, day.route_fares)
    unknown = sorted(set(out_unknown + back_unknown))
    total = None if unknown else out_yen + back_yen
    routes = {leg.trip.route_id for leg in out.legs + back.legs}
    covering = [p for p in day.day_passes if p["route_ids"] is None or routes <= set(p["route_ids"])]
    best_pass = min(covering, key=lambda p: p["price_yen"]) if covering else None
    day_pass = None
    if best_pass is not None:
        day_pass = {"name": best_pass["name"], "price_yen": best_pass["price_yen"], "source": best_pass["source"],
                    "cheaper": total is not None and best_pass["price_yen"] < total}
    return {"outward_yen": None if unknown else out_yen, "return_yen": None if unknown else back_yen,
            "total_yen": total, "unknown_routes": unknown, "basis": FARE_BASIS, "day_pass": day_pass,
            "notes": list(FARE_NOTES)}


def check_outing(outing: dict, day: DayTimetable) -> dict:
    dest = outing["destinations"][0]  # the class version uses one destination
    origin, stop, activity = outing["origin"], dest["stop"], int(dest["activity_min"])
    walk_home = outing.get("walk_home_min", 0)
    walk_dest = outing.get("walk_dest_min", 0)
    transfers = outing.get("max_transfers", 0)
    appointment = dest.get("appointment")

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
    if not isinstance(transfers, int) or isinstance(transfers, bool) or not 0 <= transfers <= MAX_TRANSFERS_SUPPORTED:
        return done("unable_to_determine", "unsupported_input",
                    f"At most {MAX_TRANSFERS_SUPPORTED} transfer is supported (max_transfers must be 0 or 1).")
    for old in ("max_walk_min", "walk_min"):
        if outing.get(old, 0) != 0:
            return done("unable_to_determine", "unsupported_input",
                        f"{old} is no longer used; give the walking times as walk_home_min and walk_dest_min.")
    for field_name, value in (("walk_home_min", walk_home), ("walk_dest_min", walk_dest)):
        if not isinstance(value, int) or isinstance(value, bool) or value < 0:
            return done("unable_to_determine", "unsupported_input",
                        f"{field_name} must be a whole number of minutes, 0 or more.")

    with_transfers = transfers >= 1
    if with_transfers:
        result["notes"] = [NO_DELAY_NOTE]

    if not day.in_valid_dates:
        return done("unable_to_determine", "date_outside_timetable",
                    f"{day.day.isoformat()} is outside the dates this timetable is valid for.")
    for name in (origin, stop):
        if name not in day.stop_names:
            return done("unable_to_determine", "unknown_stop", f"The stop '{name}' is not in the timetable.")
    if not day.trips:
        return done("no_suitable_journey", "no_service_on_date", f"No bus runs on {day.day.isoformat()}.")

    how = "bus, direct or with one transfer," if with_transfers else "direct bus"
    unassessed_note = ("Some connections between separate poles were not assessed, because a stop location is "
                       "missing in the data.")

    # Outward
    outs, f_outs = _journeys(day, origin, stop, transfers)
    out_not_before = _parse_hhmm(outing["earliest_departure"]) + walk_home
    out_arrive_by = _parse_hhmm(appointment) - walk_dest if appointment else None
    out, f_out = _choose(outs, out_not_before, out_arrive_by)
    if out is None:
        if f_outs["missing_time"]:
            return done("unable_to_determine", "missing_time",
                        f"A bus from {origin} to {stop} has no time in the data.")
        if f_outs["unknown_walk"]:
            return done("unable_to_determine", "missing_location",
                        f"A connection from {origin} to {stop} needs a walk between two poles, but a stop location "
                        f"is missing in the data, so the walk is unknown.")
        if appointment and f_out["too_late"]:
            walking = f", with {walk_dest} minutes' walk from the stop" if walk_dest else ""
            return done("no_suitable_journey", "arrives_after_appointment",
                        f"No {how} from {origin} after {outing['earliest_departure']} reaches {stop} in time for "
                        f"the {appointment} appointment{walking}.")
        walking = f" with {walk_home} minutes' walk to the stop" if walk_home else ""
        return done("no_suitable_journey", "no_outward_trip",
                    f"No {how} goes from {origin} to {stop} after {outing['earliest_departure']}{walking}.")
    result["outward"] = {"trip_id": out.legs[0].trip.trip_id, "leave_home": _hhmm(out.depart - walk_home),
                         "depart": _hhmm(out.depart), "arrive": _hhmm(out.arrive)}
    if with_transfers:
        result["outward"].update(legs=_leg_dicts(out), transfers=out.transfers,
                                 backup=_backup(outs, out, out_not_before, out_arrive_by))
        if f_outs["unknown_walk"]:
            result["notes"].append(unassessed_note)
    arrive = out.arrive

    # Activity: starts after walking from the stop, and not before the appointment
    start = arrive + walk_dest
    if appointment:
        start = max(start, _parse_hhmm(appointment))
    end = start + activity
    result["activity"] = {"start": _hhmm(start), "end": _hhmm(end)}

    # Return: walk back to the stop, and be home (after walking) by the deadline
    deadline = _parse_hhmm(outing["return_deadline"])
    backs, f_backs = _journeys(day, stop, origin, transfers)
    back_not_before, back_arrive_by = end + walk_dest, deadline - walk_home
    back, f_back = _choose(backs, back_not_before, back_arrive_by)
    if back is not None:
        result["return"] = {"trip_id": back.legs[0].trip.trip_id, "depart": _hhmm(back.depart),
                            "arrive": _hhmm(back.arrive), "home": _hhmm(back.arrive + walk_home)}
        if with_transfers:
            result["return"].update(legs=_leg_dicts(back), transfers=back.transfers,
                                    backup=_backup(backs, back, back_not_before, back_arrive_by))
            if f_backs["unknown_walk"] and unassessed_note not in result["notes"]:
                result["notes"].append(unassessed_note)
        result["fare"] = _fare(out, back, day)
        budget = outing.get("budget_yen")
        if budget is not None:
            fare = result["fare"]
            if fare["total_yen"] is None:
                return done("unable_to_determine", "fare_unknown",
                            f"The journeys work by the timetable, but the fare is not published for route(s) "
                            f"{', '.join(fare['unknown_routes'])}, so the budget of ¥{budget} cannot be checked.")
            ways = [fare["total_yen"]] + ([fare["day_pass"]["price_yen"]] if fare["day_pass"] else [])
            if min(ways) > budget:
                pass_text = (f", or ¥{fare['day_pass']['price_yen']} with a {fare['day_pass']['name']}"
                             if fare["day_pass"] else "")
                return done("no_suitable_journey", "over_budget",
                            f"The journeys work by the timetable, but the fare is ¥{fare['total_yen']} in cash"
                            f"{pass_text}, over the budget of ¥{budget}.")
        walking = (f" (walking {walk_home} minutes at home, {walk_dest} at {stop})"
                   if walk_home or walk_dest else "")
        if not with_transfers:
            return done("works_by_timetable", "ok",
                        f"The {result['outward']['depart']} bus from {origin} "
                        f"reaches {stop} at {result['outward']['arrive']}. After {activity} minutes there, the "
                        f"{result['return']['depart']} bus gets back to {origin} at {result['return']['arrive']}; "
                        f"home at {result['return']['home']}, before {outing['return_deadline']}{walking}.")
        appt = f" for the {appointment} appointment" if appointment else ""
        return done("works_by_timetable", "ok",
                    f"Going: {_describe(out)}. At {stop}{appt} from {_hhmm(start)} to {_hhmm(end)}. "
                    f"Coming back: {_describe(back)}. Home at {result['return']['home']}, before "
                    f"{outing['return_deadline']}{walking}.")
    if f_backs["missing_time"]:
        return done("unable_to_determine", "missing_time",
                    f"A bus from {stop} back to {origin} has no time in the data.")
    if f_backs["unknown_walk"]:
        return done("unable_to_determine", "missing_location",
                    f"A connection from {stop} back to {origin} needs a walk between two poles, but a stop location "
                    f"is missing in the data, so the walk is unknown.")
    if f_back["too_late"]:
        walking = f" (with {walk_home} minutes' walk home)" if walk_home else ""
        return done("no_suitable_journey", "return_after_deadline",
                    f"A bus back leaves after {_hhmm(end + walk_dest)}, but it gets home after "
                    f"{outing['return_deadline']}{walking}.")
    if f_back["too_early"]:
        return done("no_suitable_journey", "return_after_last_departure",
                    f"{stop} is reached at {_hhmm(arrive)} and the activity ends at {_hhmm(end)}, "
                    f"but the last bus back leaves before {_hhmm(end + walk_dest)}.")
    return done("no_suitable_journey", "no_return_trip", f"No {how} goes from {stop} back to {origin} that day.")
