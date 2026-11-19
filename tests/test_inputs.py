"""Validate malformed requests before they reach the outing engine."""

from copy import deepcopy

import pytest

from lwd.engine.inputs import CONTRACT_VERSION, validate_outing


def outing(**changes):
    value = {
        "outing_id": "demo-001",
        "date": "2026-11-20",
        "origin": "Station",
        "destinations": [{"stop": "Hospital", "activity_min": 60}],
        "earliest_departure": "07:30",
        "return_deadline": "13:00",
    }
    value.update(changes)
    return value


def test_normalizes_form_numbers_without_changing_the_callers_request():
    raw = outing(origin=" Station ", destinations=[{"stop": "Hospital", "activity_min": "60"}],
                 walk_home_min="5", walk_dest_min="10", max_transfers="0", about={"note": "fictional"})
    before = deepcopy(raw)
    checked = validate_outing(raw)
    assert CONTRACT_VERSION == "1"
    assert checked["origin"] == "Station"
    assert checked["destinations"][0]["activity_min"] == 60
    assert (checked["walk_home_min"], checked["walk_dest_min"], checked["max_transfers"]) == (5, 10, 0)
    checked["about"]["note"] = "changed"
    assert raw == before


def test_defaults_supported_limits_and_keeps_unknown_stop_for_the_engine():
    checked = validate_outing(outing(origin="A stop not in the feed"))
    assert checked["origin"] == "A stop not in the feed"
    assert (checked["walk_home_min"], checked["walk_dest_min"], checked["max_transfers"]) == (0, 0, 0)


@pytest.mark.parametrize("field,value", [
    ("date", "2026-02-30"), ("date", "20261120"), ("date", "2026-1-2"),
    ("earliest_departure", "24:00"), ("earliest_departure", "9:00"),
    ("return_deadline", "13:60"), ("return_deadline", "13:00:00"),
    ("return_deadline", "07:29"), ("origin", " "), ("origin", 3),
    ("outing_id", ""), ("walk_home_min", -1), ("walk_dest_min", 241),
    ("walk_dest_min", True), ("walk_home_min", 5.5), ("max_transfers", -1),
])
def test_rejects_malformed_top_level_values(field, value):
    with pytest.raises(ValueError, match=field):
        validate_outing(outing(**{field: value}))


@pytest.mark.parametrize("destinations", [
    [], None, "Hospital", [{"stop": "Hospital", "activity_min": 60}] * 2,
    [None], [{"stop": "", "activity_min": 60}], [{"stop": "Hospital"}],
    [{"stop": "Hospital", "activity_min": 0}], [{"stop": "Hospital", "activity_min": 1441}],
    [{"stop": "Hospital", "activity_min": "1.5"}], [{"stop": "Hospital", "activity_min": False}],
])
def test_rejects_invalid_destination_or_activity(destinations):
    with pytest.raises(ValueError, match="destination|activity"):
        validate_outing(outing(destinations=destinations))


def test_rejects_missing_required_fields_and_non_object_request():
    with pytest.raises(ValueError, match="outing"):
        validate_outing([])
    for field in ("outing_id", "date", "origin", "destinations", "earliest_departure", "return_deadline"):
        value = outing()
        del value[field]
        with pytest.raises(ValueError, match=field):
            validate_outing(value)


def test_preserves_supported_structure_but_unsupported_features_for_engine_result():
    checked = validate_outing(outing(max_transfers="1", max_walk_min="10", walk_min="5"))
    assert (checked["max_transfers"], checked["max_walk_min"], checked["walk_min"]) == (1, 10, 5)


@pytest.mark.parametrize("field,value", [
    ("appointment_time", "10:00"), ("arrival_window", ["09:00", "10:00"]),
    ("budget", 500), ("max_fare", 500), ("arrive_by", "10:00"),
])
def test_unsupported_conditions_are_rejected_instead_of_ignored(field, value):
    with pytest.raises(ValueError, match=field):
        validate_outing(outing(**{field: value}))
    destination = {"stop": "Hospital", "activity_min": 60, field: value}
    with pytest.raises(ValueError, match=field):
        validate_outing(outing(destinations=[destination]))


def test_explicit_reference_metadata_survives_without_becoming_calculation_inputs():
    value = outing(about={"who": "fictional"}, expected={"status": "works_by_timetable"},
                   reference={"source": "city timetable"}, reference_check={"human_confirmation": False},
                   metadata={"review_notes": "Independent check still pending"})
    checked = validate_outing(value)
    for field in ("about", "expected", "reference", "reference_check", "metadata"):
        assert checked[field] == value[field]


def test_unknown_nested_fields_and_misspelled_constraints_are_not_silently_accepted():
    with pytest.raises(ValueError, match="walk_hmoe_min"):
        validate_outing(outing(walk_hmoe_min=30))
    with pytest.raises(ValueError, match="activity_end"):
        validate_outing(outing(destinations=[{"stop": "Hospital", "activity_min": 60, "activity_end": "11:30"}]))
