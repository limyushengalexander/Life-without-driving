"""Reference outings tc-002 to tc-011 (added 2026-11-25), against expectations read from the city's PDFs.

The expected values were written into each outing file from the timetable PDFs before the engine was run on them.
reference_check.human_confirmation is "pending" until a person checks; tc-002 to tc-004 are "recorded" and tc-005 to
tc-011 "spot_checked" (Nov 25). Together with hc-001 to
hc-005 and tc-001 they make 16 cases; with Alex's 5 held-out cases (D-21), 21 for Tier 3 ([N] = 20-30).
"""

import json
from datetime import date
from pathlib import Path

import pytest

from lwd.data.timetable import load_day, open_database
from lwd.engine.inputs import validate_outing
from lwd.engine.journey import check_outing

ROOT = Path(__file__).resolve().parent.parent
REAL_DB = ROOT / "data" / "lwd.sqlite"
IDS = ("tc-002", "tc-003", "tc-004", "tc-005", "tc-006", "tc-007", "tc-008", "tc-009", "tc-010", "tc-011")


def read_case(outing_id):
    return json.loads((ROOT / "outings" / f"{outing_id}.json").read_text(encoding="utf-8"))


def assert_expected(actual, expected, path="result"):
    """Compare the fields written from the PDFs; extra result fields are allowed."""
    if isinstance(expected, dict):
        assert isinstance(actual, dict), path
        for key, value in expected.items():
            assert key in actual, f"{path}.{key} is missing"
            assert_expected(actual[key], value, f"{path}.{key}")
    elif isinstance(expected, list):
        assert isinstance(actual, list) and len(actual) == len(expected), path
        for i, (a, e) in enumerate(zip(actual, expected)):
            assert_expected(a, e, f"{path}.{i}")
    else:
        assert actual == expected, path


def test_added_cases_are_documented_and_cover_new_reasons():
    cases = [read_case(i) for i in IDS]
    for o in cases:
        validate_outing(o)
        assert o["about"]["who"] and o["about"]["why_values"]
        review = o["reference_check"]
        assert review["sources"] and review["reasoning"] and len(review["feed_snapshot"]["sha256"]) == 64
    assert {o["expected"]["reason_code"] for o in cases} >= {
        "no_service_on_date", "arrives_after_appointment", "over_budget", "ok", "return_after_last_departure",
        "no_outward_trip"}


@pytest.mark.skipif(not REAL_DB.exists(), reason="download and import the audited An-bus snapshot first")
@pytest.mark.parametrize("outing_id", IDS)
def test_added_outing_matches_the_pdf_reading(outing_id):
    outing = read_case(outing_id)
    with open_database(REAL_DB) as conn:
        sha256 = outing["reference_check"]["feed_snapshot"]["sha256"]
        row = conn.execute("SELECT feed_id FROM feeds WHERE sha256 = ?", (sha256,)).fetchone()
        assert row is not None, "Audited snapshot is absent: re-import it or review expectations against the new source."
        timetable = load_day(conn, row[0], date.fromisoformat(outing["date"]))
    assert_expected(check_outing(validate_outing(outing), timetable), outing["expected"])
