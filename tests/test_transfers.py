"""Tests for R3a (one transfer) and appointment times (R2), decisions D-38 to D-42.

Most tests build a small made-up day in memory, so each rule is checked on its own:
  - minimum transfer = walking between the two poles + 2 minutes (D-38); walking at 80 m per minute, rounded up
    to whole minutes, on straight-line distance between pole coordinates (D-39);
  - earliest arrival, then latest departure (D-40);
  - the activity starts at the later of arrival (+ walking) and the appointment (D-41, D-42);
  - missing pole coordinates are reported as unknown, never as 0 m.
The last test is the hand-checked Tomaru Danchi case on the real An-bus data (outings/tc-001.json).

Made-up places: Danchi (home), Eki (transfer; poles E1, and E2 about 100 m north of E1), Byoin (hospital).
"""

import json
import sqlite3
from datetime import date
from pathlib import Path

import pytest

from lwd.data.timetable import DayTimetable, StopTime, Trip, load_day
from lwd.engine.inputs import validate_outing
from lwd.engine.journey import check_outing

ROOT = Path(__file__).resolve().parent.parent
REAL_DB = ROOT / "data" / "lwd.sqlite"

E1 = (36.3000, 138.9000)
E2 = (36.3009, 138.9000)  # 0.0009 degrees of latitude: about 100 m, so 2 minutes' walk at 80 m per minute
POINTS = {"D": (36.2900, 138.8900), "E1": E1, "E2": E2, "B": (36.3100, 138.9100)}
NAMES = {"D": "Danchi", "E1": "Eki", "E2": "Eki", "B": "Byoin"}


def mins(hhmm):
    h, m = hhmm.split(":")
    return int(h) * 60 + int(m)


def trip(trip_id, *calls, route="R"):
    """trip("A1", ("D", "08:00"), ("E1", "08:10")) -> a Trip with arrival = departure at each call."""
    stops = tuple(StopTime(i + 1, sid, NAMES[sid], mins(t), mins(t)) for i, (sid, t) in enumerate(calls))
    return Trip(trip_id, route, stops)


def make_day(*trips, points=None):
    return DayTimetable(
        day=date(2026, 11, 25), feed_id="f", data_version="test", in_valid_dates=True,
        stop_names={s.stop_name for t in trips for s in t.stops}, trips=list(trips),
        stop_points=dict(POINTS if points is None else points),
    )


def outing(**overrides):
    base = {
        "outing_id": "t",
        "date": "2026-11-25",
        "origin": "Danchi",
        "destinations": [{"stop": "Byoin", "activity_min": 60}],
        "earliest_departure": "07:30",
        "return_deadline": "12:00",
        "walk_home_min": 0,
        "walk_dest_min": 0,
        "max_transfers": 1,
    }
    base.update(overrides)
    return base


# Outward: A1 reaches Eki 08:10. B0 leaves 08:11 (1 minute: too short), B1 08:12 (exactly 2), B2 08:20 (backup).
# Return: C1 and C2 both connect to D1, so both reach home 11:10; C2 leaves later. D2 is the next if D1 is missed.
A1 = trip("A1", ("D", "08:00"), ("E1", "08:10"))
B0 = trip("B0", ("E1", "08:11"), ("B", "08:25"))
B1 = trip("B1", ("E1", "08:12"), ("B", "08:30"))
B2 = trip("B2", ("E1", "08:20"), ("B", "08:40"))
C1 = trip("C1", ("B", "10:00"), ("E1", "10:15"))
C2 = trip("C2", ("B", "10:40"), ("E1", "10:55"))
D1 = trip("D1", ("E1", "11:00"), ("D", "11:10"))
D2 = trip("D2", ("E1", "13:00"), ("D", "13:10"))
NETWORK = (A1, B0, B1, B2, C1, C2, D1, D2)


def boards(result_part):
    return [(leg["board"], leg["depart"], leg["alight"], leg["arrive"]) for leg in result_part["legs"]]


# --- Minimum transfer time (D-38, D-39) --------------------------------------


def test_exactly_two_minutes_connects_and_one_minute_does_not():
    r = check_outing(outing(), make_day(*NETWORK))
    assert r["status"] == "works_by_timetable"
    assert boards(r["outward"]) == [("Danchi", "08:00", "Eki", "08:10"), ("Eki", "08:12", "Byoin", "08:30")]
    t = r["outward"]["transfers"][0]
    assert (t["stop"], t["arrive"], t["depart"], t["wait_min"], t["min_transfer_min"]) == ("Eki", "08:10", "08:12", 2, 2)
    assert (r["outward"]["depart"], r["outward"]["arrive"]) == ("08:00", "08:30")


def test_one_minute_only_is_no_outward_trip():
    r = check_outing(outing(), make_day(A1, B0, C1, D1))
    assert (r["status"], r["reason_code"]) == ("no_suitable_journey", "no_outward_trip")


def test_walking_between_poles_adds_to_the_minimum():
    # Arrive at E2, leave from E1, about 100 m apart: ceil(100 / 80) = 2 minutes' walk + 2 = 4 minutes.
    a = trip("A", ("D", "08:00"), ("E2", "08:10"))
    too_soon = trip("X", ("E1", "08:13"), ("B", "08:20"))
    in_time = trip("Y", ("E1", "08:14"), ("B", "08:30"))
    r = check_outing(outing(), make_day(a, too_soon, in_time, C1, D1))
    assert boards(r["outward"])[1] == ("Eki", "08:14", "Byoin", "08:30")
    t = r["outward"]["transfers"][0]
    assert (t["min_transfer_min"], t["wait_min"]) == (4, 4)
    assert 95 <= t["walk_m"] <= 105


def test_missing_pole_coordinates_are_unknown_not_zero():
    a = trip("A", ("D", "08:00"), ("E2", "08:10"))
    b = trip("B", ("E1", "08:20"), ("B", "08:30"))
    points = dict(POINTS, E2=None)
    r = check_outing(outing(), make_day(a, b, C1, D1, points=points))
    assert (r["status"], r["reason_code"]) == ("unable_to_determine", "missing_location")


# --- Which journey is chosen (D-40) ------------------------------------------


def test_equal_arrival_prefers_the_latest_departure():
    r = check_outing(outing(), make_day(*NETWORK))
    assert boards(r["return"]) == [("Byoin", "10:40", "Eki", "10:55"), ("Eki", "11:00", "Danchi", "11:10")]
    assert r["return"]["transfers"][0]["wait_min"] == 5
    assert (r["return"]["depart"], r["return"]["arrive"], r["return"]["home"]) == ("10:40", "11:10", "11:10")


def test_loop_bus_is_boarded_the_second_time_it_passes_not_ridden_round():
    # L calls at Eki 08:12, loops, calls at Eki again 08:20, then Byoin 08:40. Same arrival and same start from
    # home either way; boarding at 08:20 means less time on the bus (tie-break after D-40).
    loop = Trip("L", "R", (
        StopTime(1, "E1", "Eki", mins("08:12"), mins("08:12")),
        StopTime(2, "O", "Oka", mins("08:15"), mins("08:15")),  # the loop; not home, or a direct trip would win
        StopTime(3, "E1", "Eki", mins("08:20"), mins("08:20")),
        StopTime(4, "B", "Byoin", mins("08:40"), mins("08:40")),
    ))
    a = trip("A", ("D", "08:00"), ("E1", "08:10"))
    r = check_outing(outing(earliest_departure="07:55"), make_day(a, loop, C1, D1))
    assert boards(r["outward"]) == [("Danchi", "08:00", "Eki", "08:10"), ("Eki", "08:20", "Byoin", "08:40")]


def test_direct_bus_is_still_found_when_transfers_are_allowed():
    direct_out = trip("P", ("D", "08:05"), ("B", "08:25"))
    direct_back = trip("Q", ("B", "10:30"), ("D", "10:50"))
    r = check_outing(outing(), make_day(direct_out, direct_back, *NETWORK))
    assert boards(r["outward"]) == [("Danchi", "08:05", "Byoin", "08:25")]
    assert r["outward"]["transfers"] == []
    assert boards(r["return"]) == [("Byoin", "10:30", "Danchi", "10:50")]


# --- Backup if the connection is missed (D-38) -------------------------------


def test_backup_is_the_next_connection_and_says_if_it_is_in_time():
    r = check_outing(outing(), make_day(*NETWORK))
    out_b = r["outward"]["backup"]
    assert (out_b["depart"], out_b["arrive"], out_b["in_time"]) == ("08:20", "08:40", True)
    back_b = r["return"]["backup"]
    assert (back_b["depart"], back_b["arrive"], back_b["in_time"]) == ("13:00", "13:10", False)


def test_no_later_connection_means_no_backup():
    r = check_outing(outing(), make_day(A1, B1, C2, D1))
    assert r["outward"]["backup"] is None
    assert r["return"]["backup"] is None


def test_result_says_no_delay_data_are_published():
    r = check_outing(outing(), make_day(*NETWORK))
    assert any("delay" in note for note in r["notes"])


# --- Transfer limit ------------------------------------------------------------


def test_max_transfers_0_does_not_transfer():
    r = check_outing(outing(max_transfers=0), make_day(*NETWORK))
    assert (r["status"], r["reason_code"]) == ("no_suitable_journey", "no_outward_trip")


def test_more_than_one_transfer_is_refused_not_ignored():
    r = check_outing(outing(max_transfers=2), make_day(*NETWORK))
    assert (r["status"], r["reason_code"]) == ("unable_to_determine", "unsupported_input")


# --- Appointment times (D-41, D-42) --------------------------------------------


def with_appointment(hhmm, minutes=60, **overrides):
    return outing(destinations=[{"stop": "Byoin", "activity_min": minutes, "appointment": hhmm}], **overrides)


def test_activity_starts_at_the_appointment_not_on_arrival():
    late_back = trip("C3", ("B", "11:05"), ("E1", "11:20"))
    late_home = trip("D3", ("E1", "11:30"), ("D", "11:40"))
    r = check_outing(with_appointment("09:00", 120), make_day(*NETWORK, late_back, late_home))
    assert r["activity"] == {"start": "09:00", "end": "11:00"}
    assert boards(r["return"])[0] == ("Byoin", "11:05", "Eki", "11:20")


def test_arriving_after_the_appointment_is_no_suitable_journey():
    r = check_outing(with_appointment("08:20"), make_day(*NETWORK))
    assert (r["status"], r["reason_code"]) == ("no_suitable_journey", "arrives_after_appointment")


def test_appointment_counts_the_walk_from_the_stop():
    # B1 arrives 08:30; with 5 minutes' walk the resident is there at 08:35, too late for 08:32.
    r = check_outing(with_appointment("08:32", walk_dest_min=5), make_day(A1, B1, C1, D1))
    assert r["reason_code"] == "arrives_after_appointment"
    r = check_outing(with_appointment("08:35", walk_dest_min=5), make_day(A1, B1, C1, D1))
    assert r["activity"]["start"] == "08:35"


def test_appointment_before_any_arrival_and_no_appointment_at_all():
    r = check_outing(with_appointment("08:00"), make_day(*NETWORK))
    assert r["reason_code"] == "arrives_after_appointment"
    r = check_outing(outing(), make_day(*NETWORK))  # no appointment: starts on arrival, as before
    assert r["activity"]["start"] == "08:30"


def test_appointment_is_validated():
    ok = validate_outing(with_appointment("09:00"))
    assert ok["destinations"][0]["appointment"] == "09:00"
    with pytest.raises(ValueError, match="appointment"):
        validate_outing(with_appointment("9am"))


def test_max_transfers_1_is_accepted_by_validation():
    assert validate_outing(outing(max_transfers=1))["max_transfers"] == 1


# --- Hand-checked case on the real data ----------------------------------------

needs_real_data = pytest.mark.skipif(not REAL_DB.exists(), reason="run scripts/fetch_gtfs.py first")


@needs_real_data
def test_hand_checked_tomaru_danchi_to_usui_hospital():
    case = json.loads((ROOT / "outings" / "tc-001.json").read_text(encoding="utf-8"))
    conn = sqlite3.connect(REAL_DB)
    try:
        feed_id = conn.execute("SELECT feed_id FROM feeds ORDER BY imported_at DESC LIMIT 1").fetchone()[0]
        day = load_day(conn, feed_id, date.fromisoformat(case["date"]))
    finally:
        conn.close()
    r = check_outing(validate_outing(case), day)
    e = case["expected"]
    assert (r["status"], r["reason_code"]) == (e["status"], e["reason_code"])
    assert r["activity"] == e["activity"]
    for side in ("outward", "return"):
        got, want = r[side], e[side]
        for key in ("depart", "arrive"):
            assert got[key] == want[key], (side, key)
        assert boards(got) == [(l["board"], l["depart"], l["alight"], l["arrive"]) for l in want["legs"]], side
        assert [(t["stop"], t["arrive"], t["depart"], t["wait_min"]) for t in got["transfers"]] == [
            (t["stop"], t["arrive"], t["depart"], t["wait_min"]) for t in want["transfers"]
        ], side
        b = got["backup"]
        assert (b["depart"], b["arrive"], b["in_time"]) == (
            want["backup"]["depart"], want["backup"]["arrive"], want["backup"]["in_time"]
        ), side
    assert r["outward"]["leave_home"] == e["outward"]["leave_home"]
    assert r["return"]["home"] == e["return"]["home"]
