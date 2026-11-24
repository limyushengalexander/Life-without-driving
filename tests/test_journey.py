"""Tests for R2–R4: checking one outing against the timetable.

The small test feed (tests/fixtures/mini_gtfs), weekdays in November 2026:
  T1  Station 08:00 -> Hospital 08:15
  T2  Hospital 12:00 -> Station 12:15
  T3  Station 09:00 -> Town Hall (no times) -> Market 09:30
"""

import sqlite3
import zipfile
from datetime import date
from pathlib import Path

import pytest

from lwd.data.gtfs_import import import_feed
from lwd.data.timetable import load_day
from lwd.engine.journey import check_outing

ROOT = Path(__file__).resolve().parent.parent
FIXTURE = Path(__file__).parent / "fixtures" / "mini_gtfs"


@pytest.fixture
def mini_db(tmp_path):
    zip_path = tmp_path / "feed.zip"
    with zipfile.ZipFile(zip_path, "w") as z:
        for f in FIXTURE.iterdir():
            z.write(f, f.name)
    db_path = tmp_path / "test.sqlite"
    feed_id = import_feed(
        zip_path, db_path, source_url="https://example.org/", licence="test", retrieved_at="2026-11-13T00:00:00Z"
    )
    conn = sqlite3.connect(db_path)
    yield conn, feed_id
    conn.close()


def outing(**overrides):
    base = {
        "outing_id": "t",
        "date": "2026-11-20",  # Friday
        "origin": "Station",
        "destinations": [{"stop": "Hospital", "activity_min": 60}],
        "earliest_departure": "07:30",
        "return_deadline": "13:00",
        "walk_home_min": 0,
        "walk_dest_min": 0,
        "max_transfers": 0,
    }
    base.update(overrides)
    return base


def run(db, o):
    conn, feed_id = db
    day = load_day(conn, feed_id, date.fromisoformat(o["date"]))
    return check_outing(o, day)


# --- Small test feed -------------------------------------------------------


def test_works(mini_db):
    r = run(mini_db, outing())
    assert r["status"] == "works_by_timetable"
    assert r["reason_code"] == "ok"
    assert r["outward"] == {"trip_id": "T1", "leave_home": "08:00", "depart": "08:00", "arrive": "08:15"}
    assert r["activity"] == {"start": "08:15", "end": "09:15"}
    assert r["return"] == {"trip_id": "T2", "depart": "12:00", "arrive": "12:15", "home": "12:15"}
    assert r["assumptions"] == {"walk_home_min": 0, "walk_dest_min": 0, "max_transfers": 0}
    assert r["data_version"]


def test_return_after_deadline(mini_db):
    r = run(mini_db, outing(return_deadline="12:10"))
    assert (r["status"], r["reason_code"]) == ("no_suitable_journey", "return_after_deadline")
    assert r["return"] is None


def test_return_after_last_departure(mini_db):
    r = run(mini_db, outing(destinations=[{"stop": "Hospital", "activity_min": 240}]))  # ends 12:15
    assert (r["status"], r["reason_code"]) == ("no_suitable_journey", "return_after_last_departure")


def test_no_return_trip_at_all(mini_db):
    r = run(mini_db, outing(destinations=[{"stop": "Market", "activity_min": 30}]))
    assert r["outward"]["arrive"] == "09:30"
    assert (r["status"], r["reason_code"]) == ("no_suitable_journey", "no_return_trip")


def test_no_outward_trip(mini_db):
    r = run(mini_db, outing(earliest_departure="08:30"))
    assert (r["status"], r["reason_code"]) == ("no_suitable_journey", "no_outward_trip")
    assert r["outward"] is None


def test_holiday_and_sunday_have_no_service(mini_db):
    for d in ["2026-11-23", "2026-11-22"]:
        r = run(mini_db, outing(date=d))
        assert (r["status"], r["reason_code"]) == ("no_suitable_journey", "no_service_on_date"), d


def test_date_outside_timetable(mini_db):
    r = run(mini_db, outing(date="2026-12-01"))
    assert (r["status"], r["reason_code"]) == ("unable_to_determine", "date_outside_timetable")


def test_unknown_stop(mini_db):
    r = run(mini_db, outing(destinations=[{"stop": "Nowhere", "activity_min": 30}]))
    assert (r["status"], r["reason_code"]) == ("unable_to_determine", "unknown_stop")


def test_missing_time(mini_db):
    r = run(mini_db, outing(destinations=[{"stop": "Town Hall", "activity_min": 30}]))
    assert (r["status"], r["reason_code"]) == ("unable_to_determine", "missing_time")


# --- Hand-checked outings on the real An-bus data ---------------------------
# Checked by eye against the city's KS timetable PDF on 2026-11-13.

REAL_DB = ROOT / "data" / "lwd.sqlite"
needs_real_data = pytest.mark.skipif(not REAL_DB.exists(), reason="run scripts/fetch_gtfs.py first")


@pytest.fixture
def real_db():
    conn = sqlite3.connect(REAL_DB)
    feed_id = conn.execute("SELECT feed_id FROM feeds ORDER BY imported_at DESC LIMIT 1").fetchone()[0]
    yield conn, feed_id
    conn.close()


@needs_real_data
def test_hand_checked_1_weekday_morning_shopping(real_db):
    r = run(
        real_db,
        {
            "outing_id": "hc-001",
            "date": "2026-11-17",
            "origin": "みのりが丘３番街",
            "destinations": [{"stop": "ベイシアモール入口", "activity_min": 60}],
            "earliest_departure": "09:00",
            "return_deadline": "13:00",
            "walk_home_min": 0,
            "walk_dest_min": 0,
            "max_transfers": 0,
        },
    )
    assert r["status"] == "works_by_timetable"
    assert (r["outward"]["depart"], r["outward"]["arrive"]) == ("09:18", "09:47")
    assert r["activity"]["end"] == "10:47"
    assert (r["return"]["depart"], r["return"]["arrive"]) == ("12:07", "12:28")


@needs_real_data
def test_hand_checked_2_saturday_evening_shopping(real_db):
    r = run(
        real_db,
        {
            "outing_id": "hc-002",
            "date": "2026-11-14",
            "origin": "みのりが丘３番街",
            "destinations": [{"stop": "ベイシアモール入口", "activity_min": 60}],
            "earliest_departure": "15:30",
            "return_deadline": "20:00",
            "walk_home_min": 0,
            "walk_dest_min": 0,
            "max_transfers": 0,
        },
    )
    assert (r["outward"]["depart"], r["outward"]["arrive"]) == ("15:58", "16:27")
    assert (r["status"], r["reason_code"]) == ("no_suitable_journey", "return_after_last_departure")


# --- Walking time (R3 decision log, 2026-11-18 17:48, 17:51 and 21:08) -----------
# Two given walking times: walk_home_min (home <-> start stop) and walk_dest_min (destination stop <-> destination).
# Each is used going and coming back, since it is the same path in reverse.
# Small feed: T1 Station 08:00 -> Hospital 08:15; T2 Hospital 12:00 -> Station 12:15.


def test_home_side_walking_shifts_leaving_and_getting_home(mini_db):
    r = run(mini_db, outing(walk_home_min=10))
    assert r["status"] == "works_by_timetable"
    assert r["outward"]["leave_home"] == "07:50"  # 08:00 bus, 10 min walk to the stop
    assert r["activity"] == {"start": "08:15", "end": "09:15"}  # no walk at the destination side
    assert (r["return"]["depart"], r["return"]["arrive"], r["return"]["home"]) == ("12:00", "12:15", "12:25")
    assert r["assumptions"] == {"walk_home_min": 10, "walk_dest_min": 0, "max_transfers": 0}


def test_destination_side_walking_shifts_the_activity_only(mini_db):
    r = run(mini_db, outing(walk_dest_min=10))
    assert r["status"] == "works_by_timetable"
    assert r["outward"]["leave_home"] == "08:00"
    assert r["activity"] == {"start": "08:25", "end": "09:25"}  # bus 08:15 + 10 min walk; 60 min there
    assert r["return"]["home"] == "12:15"
    assert r["assumptions"] == {"walk_home_min": 0, "walk_dest_min": 10, "max_transfers": 0}


def test_walk_to_the_stop_can_miss_the_bus(mini_db):
    # Leave home at 07:55, 10 min walk: at the stop 08:05, after the only bus (08:00).
    r = run(mini_db, outing(walk_home_min=10, earliest_departure="07:55"))
    assert (r["status"], r["reason_code"]) == ("no_suitable_journey", "no_outward_trip")


def test_walk_home_can_miss_the_deadline(mini_db):
    # The bus is back at 12:15; with 10 min walk home, home at 12:25, after a 12:20 deadline.
    r = run(mini_db, outing(walk_home_min=10, return_deadline="12:20"))
    assert (r["status"], r["reason_code"]) == ("no_suitable_journey", "return_after_deadline")


def test_walk_back_to_the_stop_can_miss_the_last_bus(mini_db):
    # Activity 08:25-11:55; with 10 min walk back to the stop, at the stop 12:05, after the 12:00 bus.
    r = run(mini_db, outing(walk_dest_min=10, destinations=[{"stop": "Hospital", "activity_min": 210}]))
    assert (r["status"], r["reason_code"]) == ("no_suitable_journey", "return_after_last_departure")


def test_more_than_one_transfer_is_not_supported(mini_db):
    # One transfer is supported since D-42 (tests/test_transfers.py); two or more are refused, not ignored.
    r = run(mini_db, outing(max_transfers=2))
    assert (r["status"], r["reason_code"]) == ("unable_to_determine", "unsupported_input")


def test_old_walking_fields_are_not_silently_ignored(mini_db):
    for old in ({"max_walk_min": 10}, {"walk_min": 10}):
        r = run(mini_db, outing(**old))
        assert (r["status"], r["reason_code"]) == ("unable_to_determine", "unsupported_input"), old


def test_negative_walking_is_refused(mini_db):
    for field in ("walk_home_min", "walk_dest_min"):
        r = run(mini_db, outing(**{field: -5}))
        assert (r["status"], r["reason_code"]) == ("unable_to_determine", "unsupported_input"), field


@needs_real_data
def test_hand_checked_1_with_5_minutes_walking(real_db):
    """Hand-checked by Taka and Alex on Nov 18 against the city's KS timetable PDF (outings/hc-001.json)."""
    r = run(
        real_db,
        {
            "outing_id": "hc-001-walk-5",
            "date": "2026-11-17",
            "origin": "みのりが丘３番街",
            "destinations": [{"stop": "ベイシアモール入口", "activity_min": 60}],
            "earliest_departure": "09:00",
            "return_deadline": "13:00",
            "walk_home_min": 5,
            "walk_dest_min": 5,
            "max_transfers": 0,
        },
    )
    assert r["status"] == "works_by_timetable"
    assert (r["outward"]["depart"], r["outward"]["arrive"]) == ("09:18", "09:47")
    assert r["activity"] == {"start": "09:52", "end": "10:52"}
    assert (r["return"]["depart"], r["return"]["arrive"], r["return"]["home"]) == ("12:07", "12:28", "12:33")
