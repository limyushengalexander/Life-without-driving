"""Compare five documented reference outings with expectations reviewed from sources.

Expected times are recorded in the outing files before running the engine. Only
hc-001 and hc-002 have recorded human checks; the other three await confirmation.
Real-data checks need the exact audited GTFS snapshot, not an arbitrary new feed.
"""

import json
from datetime import date
from pathlib import Path

import pytest

from lwd.data.timetable import load_day, open_database
from lwd.engine.journey import check_outing


ROOT = Path(__file__).resolve().parent.parent
IDS = tuple(f"hc-{n:03}" for n in range(1, 6))
REAL_DB = ROOT / "data" / "lwd.sqlite"


def read_case(outing_id):
    return json.loads((ROOT / "outings" / f"{outing_id}.json").read_text(encoding="utf-8"))


def test_reference_set_has_five_documented_cases_and_all_three_results():
    cases = [read_case(outing_id) for outing_id in IDS]
    assert {o["expected"]["status"] for o in cases} == {
        "works_by_timetable", "no_suitable_journey", "unable_to_determine"
    }
    for o in cases:
        assert o["outing_id"] in IDS
        assert o["about"]["who"] and o["about"]["why_values"]
        review = o["reference_check"]
        assert review["sources"]
        assert review["reasoning"]
        snapshot = review["feed_snapshot"]
        assert snapshot["source_url"].startswith("https://api.gtfs-data.jp/")
        assert snapshot["retrieved_at"]
        assert len(snapshot["sha256"]) == 64
    assert [o["reference_check"]["human_confirmation"] for o in cases] == [
        "recorded", "recorded", "recorded", "recorded", "recorded"
    ]


def assert_expected(actual, expected, path="result"):
    """Compare the independently documented fields; allow extra result metadata."""
    if isinstance(expected, dict):
        assert isinstance(actual, dict), path
        for key, value in expected.items():
            assert key in actual, f"{path}.{key} is missing"
            assert_expected(actual[key], value, f"{path}.{key}")
    else:
        assert actual == expected, path


@pytest.mark.skipif(not REAL_DB.exists(), reason="download and import the audited An-bus snapshot first")
@pytest.mark.parametrize("outing_id", IDS)
def test_reference_outing_matches_source_expectation(outing_id):
    outing = read_case(outing_id)
    with open_database(REAL_DB) as conn:
        sha256 = outing["reference_check"]["feed_snapshot"]["sha256"]
        row = conn.execute("SELECT feed_id FROM feeds WHERE sha256 = ?", (sha256,)).fetchone()
        assert row is not None, "Audited snapshot is absent: re-import it or review expectations against the new source."
        timetable = load_day(conn, row[0], date.fromisoformat(outing["date"]))
    result = check_outing(outing, timetable)
    assert_expected(result, outing["expected"])
