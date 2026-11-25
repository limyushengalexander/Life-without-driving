"""Tests for R6: applying a predefined timetable change and classifying each reference outing.

A scenario is a JSON file in scenarios/ with a list of changes:
  {"op": "remove_trip", "trip_id": ...}
  {"op": "shift_trip", "trip_id": ..., "minutes": n}
  {"op": "add_copy", "trip_id": ..., "new_trip_id": ..., "minutes": n, "on": ["saturday", ...]}
Changes are applied to the loaded day's timetable, never to the database (the data layer only supplies trips).
Classification against the result without the change:
  unresolved - either result is unable_to_determine;
  improved   - failed before and works after, or both work and home is earlier (same home: leaves home later);
  worsened   - the opposite;
  unchanged  - otherwise.
"""

import json
import sqlite3
from datetime import date
from pathlib import Path

import pytest

from lwd.data.timetable import DayTimetable, StopTime, Trip, load_day, load_trips
from lwd.engine.inputs import validate_outing
from lwd.engine.journey import check_outing
from lwd.engine.scenarios import apply_changes, classify, validate_scenario

ROOT = Path(__file__).resolve().parent.parent
REAL_DB = ROOT / "data" / "lwd.sqlite"
NAMES = {"D": "Danchi", "B": "Byoin"}


def mins(hhmm):
    h, m = hhmm.split(":")
    return int(h) * 60 + int(m)


def trip(trip_id, *calls):
    return Trip(trip_id, "R", tuple(StopTime(i + 1, s, NAMES[s], mins(t), mins(t)) for i, (s, t) in enumerate(calls)))


OUT = trip("OUT", ("D", "08:00"), ("B", "08:30"))
BACK = trip("BACK", ("B", "11:00"), ("D", "11:30"))
LATE = trip("LATE", ("B", "14:00"), ("D", "14:30"))  # runs on weekdays only in these tests
ALL = {t.trip_id: t for t in (OUT, BACK, LATE)}


def make_day(d, *trips):
    return DayTimetable(day=d, feed_id="f", data_version="test", in_valid_dates=True,
                        stop_names={"Danchi", "Byoin"}, trips=list(trips),
                        stop_points={"D": (36.29, 138.89), "B": (36.31, 138.91)})


WED, SAT = date(2026, 11, 25), date(2026, 11, 28)


def outing(**overrides):
    base = {"outing_id": "t", "date": "2026-11-25", "origin": "Danchi",
            "destinations": [{"stop": "Byoin", "activity_min": 60}],
            "earliest_departure": "07:30", "return_deadline": "13:00",
            "walk_home_min": 0, "walk_dest_min": 0, "max_transfers": 1}
    base.update(overrides)
    return base


def ids(day):
    return sorted(t.trip_id for t in day.trips)


# --- Applying changes -------------------------------------------------------------


def test_remove_trip():
    day = apply_changes(make_day(WED, OUT, BACK), [{"op": "remove_trip", "trip_id": "BACK"}], ALL)
    assert ids(day) == ["OUT"]


def test_changes_do_not_alter_the_original_day():
    original = make_day(WED, OUT, BACK)
    apply_changes(original, [{"op": "remove_trip", "trip_id": "BACK"}], ALL)
    assert ids(original) == ["BACK", "OUT"]


def test_shift_trip_moves_every_stop():
    day = apply_changes(make_day(WED, OUT, BACK), [{"op": "shift_trip", "trip_id": "BACK", "minutes": -30}], ALL)
    back = next(t for t in day.trips if t.trip_id == "BACK")
    assert [(s.arrival_min, s.departure_min) for s in back.stops] == [(mins("10:30"),) * 2, (mins("11:00"),) * 2]


def test_add_copy_runs_only_on_the_given_weekdays():
    change = [{"op": "add_copy", "trip_id": "LATE", "new_trip_id": "LATE-SAT", "minutes": 0, "on": ["saturday"]}]
    assert "LATE-SAT" in ids(apply_changes(make_day(SAT, OUT), change, ALL))
    assert "LATE-SAT" not in ids(apply_changes(make_day(WED, OUT), change, ALL))


def test_add_copy_is_not_added_on_a_day_without_service():
    change = [{"op": "add_copy", "trip_id": "LATE", "new_trip_id": "X", "minutes": 0, "on": ["saturday"]}]
    assert ids(apply_changes(make_day(SAT), change, ALL)) == []  # e.g. a holiday: no buses at all that day


def test_a_change_to_a_trip_that_does_not_run_that_day_does_nothing():
    day = apply_changes(make_day(WED, OUT), [{"op": "remove_trip", "trip_id": "BACK"}], ALL)
    assert ids(day) == ["OUT"]


def test_unknown_trip_is_an_error_not_ignored():
    with pytest.raises(ValueError, match="NOPE"):
        apply_changes(make_day(WED, OUT), [{"op": "remove_trip", "trip_id": "NOPE"}], ALL)


@pytest.mark.parametrize("bad", [
    {"scenario_id": "s", "title": "t", "changes": []},
    {"scenario_id": "s", "title": "t", "changes": [{"op": "delete", "trip_id": "A"}]},
    {"scenario_id": "s", "title": "t", "changes": [{"op": "shift_trip", "trip_id": "A"}]},
    {"scenario_id": "s", "title": "t", "changes": [{"op": "add_copy", "trip_id": "A", "new_trip_id": "B", "minutes": 0, "on": ["someday"]}]},
])
def test_scenario_is_validated(bad):
    with pytest.raises(ValueError):
        validate_scenario(bad)


# --- Classification -------------------------------------------------------------------


def results(change, **o):
    o = outing(**o)
    before = check_outing(o, make_day(date.fromisoformat(o["date"]), *ALL.values()))
    after = check_outing(o, apply_changes(make_day(date.fromisoformat(o["date"]), *ALL.values()), change, ALL))
    return before, after


def test_losing_the_only_return_in_time_is_worsened():
    before, after = results([{"op": "remove_trip", "trip_id": "BACK"}])
    assert classify(before, after)[0] == "worsened"


def test_gaining_a_return_in_time_is_improved():
    before, after = results([{"op": "shift_trip", "trip_id": "LATE", "minutes": -150}], return_deadline="12:30",
                            destinations=[{"stop": "Byoin", "activity_min": 180}])
    # before: activity ends 11:30, BACK left at 11:00, LATE gets home 14:30 > 12:30; after: LATE 11:30 -> 12:00
    assert (before["status"], after["status"]) == ("no_suitable_journey", "works_by_timetable")
    assert classify(before, after)[0] == "improved"


def test_home_earlier_is_improved_and_later_is_worsened():
    before, after = results([{"op": "shift_trip", "trip_id": "BACK", "minutes": -10}])
    assert classify(before, after)[0] == "improved"
    assert classify(after, before)[0] == "worsened"


def test_same_times_are_unchanged():
    before, after = results([{"op": "remove_trip", "trip_id": "LATE"}])
    assert classify(before, after)[0] == "unchanged"


def test_unable_to_determine_either_side_is_unresolved():
    before, after = results([], date="2026-11-25")
    unknown = dict(after, status="unable_to_determine", reason_code="missing_time")
    assert classify(before, unknown)[0] == "unresolved"
    assert classify(unknown, before)[0] == "unresolved"


def test_classification_gives_a_reason():
    before, after = results([{"op": "remove_trip", "trip_id": "BACK"}])
    label, why = classify(before, after)
    assert "11:30" in why and after["reason_code"] in why


# --- Data layer: every trip of the feed, whatever the day ----------------------------------

needs_real_data = pytest.mark.skipif(not REAL_DB.exists(), reason="run scripts/fetch_gtfs.py first")


@needs_real_data
def test_load_trips_includes_trips_that_do_not_run_on_saturdays():
    conn = sqlite3.connect(REAL_DB)
    try:
        feed_id = conn.execute("SELECT feed_id FROM feeds ORDER BY imported_at DESC LIMIT 1").fetchone()[0]
        trips = load_trips(conn, feed_id)
    finally:
        conn.close()
    assert "1平日_18時05分_系統1102" in trips and "2平日土曜_11時35分_系統1102" in trips


# --- The two scenarios on the real data, against hand-reasoned expected effects -------------


def run_scenario(path):
    scenario = validate_scenario(json.loads(path.read_text(encoding="utf-8")))
    conn = sqlite3.connect(REAL_DB)
    try:
        feed_id = conn.execute("SELECT feed_id FROM feeds ORDER BY imported_at DESC LIMIT 1").fetchone()[0]
        trips = load_trips(conn, feed_id)
        labels = {}
        for case_id in scenario["expected_effects"]:
            o = validate_outing(json.loads((ROOT / "outings" / f"{case_id}.json").read_text(encoding="utf-8")))
            day = load_day(conn, feed_id, date.fromisoformat(o["date"]))
            labels[case_id] = classify(check_outing(o, day), check_outing(o, apply_changes(day, scenario["changes"], trips)))[0]
    finally:
        conn.close()
    return scenario, labels


@needs_real_data
@pytest.mark.parametrize("name", ["s1-remove-ks-1135.json", "s2-saturday-ks-1805.json"])
def test_scenario_effects_match_the_hand_reasoned_expectations(name):
    scenario, labels = run_scenario(ROOT / "scenarios" / name)
    assert labels == {k: v["label"] for k, v in scenario["expected_effects"].items()}


def test_the_two_scenarios_show_both_help_and_harm():
    labels = set()
    for name in ("s1-remove-ks-1135.json", "s2-saturday-ks-1805.json"):
        s = json.loads((ROOT / "scenarios" / name).read_text(encoding="utf-8"))
        labels |= {v["label"] for v in s["expected_effects"].values()}
        assert s["source"] and all(v["why"] for v in s["expected_effects"].values())
    assert {"improved", "worsened"} <= labels


# --- The command ------------------------------------------------------------------------------

import subprocess  # noqa: E402
import sys  # noqa: E402

SCRIPT = ROOT / "scripts" / "compare_scenario.py"


def run_command(*args):
    return subprocess.run([sys.executable, str(SCRIPT), *map(str, args)], capture_output=True, text=True,
                          encoding="utf-8", cwd=ROOT)


def test_command_without_database_exits_2_with_a_message(tmp_path):
    r = run_command(ROOT / "scenarios" / "s1-remove-ks-1135.json", "--db", tmp_path / "none.sqlite")
    assert r.returncode == 2 and "Cannot compare" in r.stderr


@needs_real_data
def test_command_prints_labels_and_counts():
    r = run_command(ROOT / "scenarios" / "s1-remove-ks-1135.json")
    assert r.returncode == 0
    data = json.loads(r.stdout.split("\n\n")[0])
    assert data["counts"]["worsened"] == 2
    assert {row["outing_id"]: row["label"] for row in data["outings"]}["tc-001"] == "worsened"
