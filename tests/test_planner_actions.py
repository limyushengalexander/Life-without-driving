"""Planner choices are bounded calculations on immutable reference evidence."""

from copy import deepcopy
from contextlib import closing
from datetime import date
import hashlib
import json
from pathlib import Path

import pytest

from lwd.data.timetable import DayTimetable, StopTime, Trip
from lwd.engine.journey import check_outing
from lwd.web import planner_actions as actions
from test_prepare_demo import demo_data


def trip(identity, origin, destination, depart, arrive):
    return Trip(identity, "R", (StopTime(1, origin, origin, depart, depart),
                                StopTime(2, destination, destination, arrive, arrive)))


@pytest.fixture
def context(monkeypatch):
    trips = {t.trip_id: t for t in (
        trip("OUT", "Home", "Hospital", 480, 510),
        trip("BACK", "Hospital", "Home", 660, 690),
    )}
    days = {}
    for when, valid in ((date(2026, 11, 25), True), (date(2027, 4, 1), False)):
        days[when] = DayTimetable(day=when, feed_id="feed", data_version="fixture", in_valid_dates=valid,
                                  stop_names={"Home", "Hospital"}, trips=list(trips.values()) if valid else [])
    inputs = [{"outing_id": name, "date": when.isoformat(), "origin": "Home",
               "destinations": [{"stop": "Hospital", "activity_min": 60}],
               "earliest_departure": "07:30", "return_deadline": "12:00",
               "walk_home_min": 0, "walk_dest_min": 0, "max_transfers": 0}
              for name, when in zip(("known", "unknown"), days)]
    snapshot = {"baseline_id": "frozen-baseline", "contract_version": 1, "feed": {"feed_id": "feed", "sha256": "feed-hash"},
                "rows": [{"outing": outing, "result": check_outing(outing, days[date.fromisoformat(outing['date'])])}
                         for outing in inputs]}
    snapshot["rows"][0]["outing"]["expected"] = {"status": "DO_NOT_SEND"}
    reads = []
    monkeypatch.setattr(actions, "load_trips", lambda conn, feed: trips)
    def load_day(conn, feed, when):
        reads.append(when)
        return days[when]
    monkeypatch.setattr(actions, "load_day", load_day)
    prepared = {
        "s1-remove-ks-1135": {"scenario_id": "s1-remove-ks-1135", "title": "Remove return",
            "changes": [{"op": "remove_trip", "trip_id": "BACK"}], "expected_effects": {"known": {"label": "worsened"}}},
        "s2-saturday-ks-1805": {"scenario_id": "s2-saturday-ks-1805", "title": "Add Saturday return",
            "changes": [{"op": "add_copy", "trip_id": "BACK", "new_trip_id": "SAT-BACK", "minutes": 0, "on": ["saturday"]}]},
    }
    monkeypatch.setattr(actions, "load_scenario", lambda path: deepcopy(prepared[Path(path).stem]))
    return snapshot, trips, days, reads


def test_trip_choices_describe_actual_published_trip(context):
    choices = actions.trip_choices(None, "feed")
    assert {item["trip_id"] for item in choices} == {"OUT", "BACK"}
    outbound = next(item for item in choices if item["trip_id"] == "OUT")
    assert all(part in outbound["label"] for part in ("Home", "Hospital", "08:00", "R"))


def test_readable_duplicate_trip_labels_are_stable_and_keep_exact_evidence_ids(context, monkeypatch):
    trips = context[1]
    identities = ["technical-trip-identity-" + suffix * 40 for suffix in ("a", "b")]
    for identity in identities:
        trips[identity] = trip(identity, "Library", "Station", 540, 570)
    choices = actions.trip_choices(None, "feed")
    labels = {item["trip_id"]: item["label"] for item in choices}
    assert all(identity not in label for identity in identities for label in labels.values())
    assert labels[identities[0]] == "R · 09:00 Library → 09:30 Station · variant 1"
    assert labels[identities[1]] == "R · 09:00 Library → 09:30 Station · variant 2"
    assert "variant" not in labels["OUT"]
    monkeypatch.setattr(actions, "load_trips", lambda conn, feed: dict(reversed(list(trips.items()))))
    assert actions.trip_choices(None, "feed") == choices
    scenario = actions.custom_scenario(None, "feed", {"operation": "remove_trip", "trip_id": identities[1]})
    assert scenario["title"] == "Remove: " + labels[identities[1]]
    evidence = actions.compare_defined(None, "feed", context[0], scenario)
    assert evidence["scenario"]["changes"] == [{"op": "remove_trip", "trip_id": identities[1]}]


@pytest.mark.parametrize("operation,extras,expected", [
    ("remove_trip", {}, {"op": "remove_trip", "trip_id": "BACK"}),
    ("shift_trip", {"minutes": "-15"}, {"op": "shift_trip", "trip_id": "BACK", "minutes": -15}),
])
def test_custom_scenario_has_one_validated_change_and_stable_id(context, operation, extras, expected):
    form = {"operation": operation, "trip_id": "BACK", **extras, "expected_effects": "untrusted", "title": "ignored"}
    scenario = actions.custom_scenario(None, "feed", form)
    assert scenario["changes"] == [expected]
    assert scenario == actions.custom_scenario(None, "feed", form)
    assert "expected_effects" not in scenario and scenario["title"] != "ignored"


@pytest.mark.parametrize("day,weekdays", [("weekday", ["monday", "tuesday", "wednesday", "thursday", "friday"]),
                                         ("saturday", ["saturday"]), ("sunday", ["sunday"])])
def test_custom_copy_keeps_times_and_explicit_day_scope(context, day, weekdays):
    scenario = actions.custom_scenario(None, "feed", {"operation": "add_copy", "trip_id": "BACK", "day": day})
    change = scenario["changes"][0]
    assert change["on"] == weekdays and change["minutes"] == 0
    assert change["new_trip_id"] not in context[1]
    assert "days with existing service" in scenario["description"]


@pytest.mark.parametrize("form", [
    {"operation": "delete_database", "trip_id": "BACK"},
    {"operation": "remove_trip", "trip_id": "unknown"},
    {"operation": "shift_trip", "trip_id": "BACK", "minutes": "61"},
    {"operation": "shift_trip", "trip_id": "BACK", "minutes": "-61"},
    {"operation": "shift_trip", "trip_id": "BACK", "minutes": "1.5"},
    {"operation": "shift_trip", "trip_id": "BACK", "minutes": True},
    {"operation": "add_copy", "trip_id": "BACK", "day": "holiday"},
])
def test_custom_inputs_reject_unbounded_or_unknown_changes(context, form):
    with pytest.raises(ValueError):
        actions.custom_scenario(None, "feed", form)


def test_shift_rejects_crossing_midnight(context):
    context[1]["EARLY"] = trip("EARLY", "Home", "Hospital", 2, 20)
    with pytest.raises(ValueError, match="same day"):
        actions.custom_scenario(None, "feed", {"operation": "shift_trip", "trip_id": "EARLY", "minutes": -5})


def test_comparison_preserves_snapshot_trips_and_unknown_result(context):
    snapshot, trips, days, _ = context
    original = deepcopy((snapshot, trips, days))
    scenario = actions.custom_scenario(None, "feed", {"operation": "remove_trip", "trip_id": "BACK"})
    evidence = actions.compare_defined(None, "feed", snapshot, scenario)
    assert evidence["comparison"]["counts"] == {"improved": 0, "worsened": 1, "unchanged": 0, "unresolved": 1}
    assert evidence["baseline_id"] == snapshot["baseline_id"] and evidence["input_sha256"]
    assert "expected" not in evidence["inputs"][0]
    assert (snapshot, trips, days) == original
    evidence["comparison"]["outings"][0]["before"]["reason"] = "changed by caller"
    assert snapshot == original[0]


def test_recommendations_are_bounded_ranked_and_identified_with_all_outcomes(context, monkeypatch):
    snapshot, trips, days, reads = context
    original = deepcopy((snapshot, trips, days))
    calls = []
    original_check = actions.check_outing
    def check(outing, day):
        calls.append(outing["outing_id"])
        return original_check(outing, day)
    monkeypatch.setattr(actions, "check_outing", check)
    result = actions.recommend_options(None, "feed", snapshot, Path("unused"), "BACK", 30)
    assert result["candidate_count"] == len(result["candidates"]) == 14
    assert result["reference_outings"] == 2 and len(calls) == 28 and len(reads) == 2
    assert result["recommendation_id"] and result["input_sha256"]
    assert "not exhaustive" in result["scope"]
    assert [item["rank"] for item in result["candidates"]] == list(range(1, 15))
    counts = [item["evidence"]["comparison"]["counts"] for item in result["candidates"]]
    assert all(row["unresolved"] == 1 for row in counts)
    assert counts[0]["improved"] == 1 and counts[0]["worsened"] == 0
    assert [(-row["improved"], row["worsened"]) for row in counts] == sorted((-row["improved"], row["worsened"]) for row in counts)
    assert all("expected_effects" not in item["evidence"]["scenario"] for item in result["candidates"])
    assert (snapshot, trips, days) == original
    again = actions.recommend_options(None, "feed", snapshot, Path("unused"), "BACK", 30)
    assert result == again


@pytest.mark.parametrize("limit", [31, -1, True, "2.5"])
def test_recommendation_budget_is_validated_before_calculation(context, limit):
    with pytest.raises(ValueError):
        actions.recommend_options(None, "feed", context[0], Path("unused"), "BACK", limit)
    assert context[3] == []


def test_recommendation_rejects_more_than_sixteen_reference_outings(context):
    snapshot = deepcopy(context[0])
    snapshot["rows"] *= 9
    with pytest.raises(ValueError, match="16"):
        actions.recommend_options(None, "feed", snapshot, Path("unused"), "BACK", 15)


def test_defined_comparison_matches_existing_sqlite_workflow_without_writes(demo_data, tmp_path):
    from lwd.data.baseline import feed_metadata, write_baseline
    from lwd.data.timetable import load_day, open_database
    from lwd.web.workflows import compare_snapshot

    database, feed_id, _, outing = demo_data
    store = tmp_path / "app.sqlite"
    with closing(open_database(database)) as conn:
        result = check_outing(outing, load_day(conn, feed_id, date.fromisoformat(outing["date"])))
        snapshot = write_baseline(store, feed_metadata(conn, feed_id), [{"outing": outing, "result": result}])
    scenario = {"scenario_id": "s1-remove-ks-1135", "title": "Remove return",
                "changes": [{"op": "remove_trip", "trip_id": "T2"}]}
    (tmp_path / "scenarios").mkdir()
    (tmp_path / "scenarios" / "s1-remove-ks-1135.json").write_text(json.dumps(scenario), encoding="utf-8")
    before_hashes = [hashlib.sha256(path.read_bytes()).hexdigest() for path in (database, store)]
    original = deepcopy(snapshot)
    with closing(open_database(database)) as conn:
        expected = compare_snapshot(conn, feed_id, snapshot, tmp_path, "s1-remove-ks-1135")
        actual = actions.compare_defined(conn, feed_id, snapshot, scenario)
    assert {key: value for key, value in actual.items() if key != "input_sha256"} == expected
    assert snapshot == original
    assert [hashlib.sha256(path.read_bytes()).hexdigest() for path in (database, store)] == before_hashes
