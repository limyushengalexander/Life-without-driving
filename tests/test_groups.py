"""Tests for R9a and R9b (Tier 3): grouped counts of fictional resident checks for the planner.

A fictional check is {"check_id", "fictional": true, "area", "purpose", "outing"}; the engine checks each outing and
the counts are grouped by area, time band (from the outing's earliest departure) and purpose, alone or combined.
Labelled as checks of fictional outings, not as residents (R9a, R20). A group with fewer than k checks is not shown,
and nothing about it is shown except that some groups were hidden (R9b; k = 5, D-48).
"""

import json
import sqlite3
from pathlib import Path

import pytest

from lwd.engine.groups import AREAS, PURPOSES, TIME_BANDS, group_checks, time_band

ROOT = Path(__file__).resolve().parent.parent


def checked(area, purpose, dep, status):
    return {"check_id": f"{area}-{purpose}-{dep}-{status}", "area": area, "purpose": purpose,
            "earliest_departure": dep, "status": status}


def many(n, area="秋間", purpose="hospital", dep="08:30", status="works_by_timetable"):
    return [dict(checked(area, purpose, dep, status), check_id=f"{area}-{i}-{status}") for i in range(n)]


@pytest.mark.parametrize("hhmm, band", [("06:00", "morning"), ("09:59", "morning"), ("10:00", "midday"),
                                         ("13:59", "midday"), ("14:00", "afternoon"), ("17:59", "afternoon"),
                                         ("18:00", "evening"), ("21:30", "evening")])
def test_time_bands(hhmm, band):
    assert time_band(hhmm) == band


def test_counts_by_area_with_each_result():
    rows = many(3) + many(2, status="no_suitable_journey") + many(1, status="unable_to_determine") + many(6, area="磯部")
    g = group_checks(rows, by=("area",), k=5)
    akima = next(x for x in g["groups"] if x["area"] == "秋間")
    assert (akima["checks"], akima["works_by_timetable"], akima["no_suitable_journey"], akima["unable_to_determine"]) == (6, 3, 2, 1)
    assert next(x for x in g["groups"] if x["area"] == "磯部")["checks"] == 6


def test_label_says_fictional_checks_not_residents():
    g = group_checks(many(5), by=("area",), k=5)
    assert "fictional" in g["label"].lower() and "checks" in g["label"].lower() and "not residents" in g["label"].lower()


def test_a_group_smaller_than_k_is_not_shown_and_leaves_no_trace():
    rows = many(5) + many(4, area="松井田")
    g = group_checks(rows, by=("area",), k=5)
    assert [x["area"] for x in g["groups"]] == ["秋間"]
    assert g["hidden_groups"] == 1
    assert "松井田" not in json.dumps(g, ensure_ascii=False)
    assert g["shown_checks"] == 5  # totals cover the shown groups only, so the hidden count cannot be worked out


def test_combined_grouping():
    rows = many(5, purpose="hospital") + many(5, purpose="shopping") + many(5, area="磯部", purpose="hospital")
    g = group_checks(rows, by=("area", "purpose"), k=5)
    assert {(x["area"], x["purpose"]) for x in g["groups"]} == {("秋間", "hospital"), ("秋間", "shopping"), ("磯部", "hospital")}


def test_time_band_grouping():
    rows = many(5, dep="08:30") + many(5, dep="15:30")
    assert {x["time_band"] for x in group_checks(rows, by=("time_band",), k=5)["groups"]} == {"morning", "afternoon"}


def test_groups_are_in_a_fixed_order():
    rows = many(5, area="磯部") + many(5, area="秋間")
    assert [x["area"] for x in group_checks(rows, by=("area",), k=5)["groups"]] == sorted(
        ["磯部", "秋間"], key=AREAS.index)


@pytest.mark.parametrize("by, k", [(("age",), 5), ((), 5), (("area",), 0)])
def test_bad_grouping_is_an_error(by, k):
    with pytest.raises(ValueError):
        group_checks(many(5), by=by, k=k)


# --- The fictional set (data) ---------------------------------------------------------------


def test_the_fictional_set_is_labelled_and_valid():
    from lwd.data.outings import load_fictional_checks
    from lwd.engine.inputs import validate_outing
    records = load_fictional_checks(ROOT / "fictional" / "checks.json")
    assert len(records) >= 100
    assert len({r["check_id"] for r in records}) == len(records)
    for r in records:
        assert r["fictional"] is True and r["area"] in AREAS and r["purpose"] in PURPOSES
        validate_outing(r["outing"])
    data = json.loads((ROOT / "fictional" / "checks.json").read_text(encoding="utf-8"))
    assert "fictional" in data["about"].lower() and data["procedure"]


def test_time_bands_are_a_fixed_list():
    assert TIME_BANDS == ("morning", "midday", "afternoon", "evening")


# --- The command on real data -----------------------------------------------------------------

REAL_DB = ROOT / "data" / "lwd.sqlite"


@pytest.mark.skipif(not REAL_DB.exists(), reason="run scripts/fetch_gtfs.py first")
def test_command_prints_groups_and_hides_small_ones():
    import subprocess
    import sys
    r = subprocess.run([sys.executable, str(ROOT / "scripts" / "group_checks.py"), "--by", "area"],
                       capture_output=True, text=True, encoding="utf-8", cwd=ROOT)
    assert r.returncode == 0, r.stderr
    data = json.loads(r.stdout.split("\n\n")[0])
    assert data["k"] == 5 and data["groups"]
    assert all(g["checks"] >= 5 for g in data["groups"])
    assert sum(g["checks"] for g in data["groups"]) == data["shown_checks"]
