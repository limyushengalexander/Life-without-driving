"""Tests for R1: importing a fixed-route GTFS feed into SQLite.

They use tests/fixtures/mini_gtfs, a small hand-made feed whose contents we know exactly:
2 routes, 4 stops, 3 trips, 7 stop times, weekday service in November 2026, no service on Nov 23.
Stop S4 has no coordinates, and stop S3 on trip T3 has no times. Both must stay NULL.
"""

import sqlite3
import zipfile
from datetime import date
from pathlib import Path

import pytest

from lwd.data.gtfs_import import active_service_ids, import_feed

FIXTURE = Path(__file__).parent / "fixtures" / "mini_gtfs"

SOURCE = {
    "source_url": "https://example.org/mini_gtfs.zip",
    "licence": "test data, not for reuse",
    "retrieved_at": "2026-11-13T16:30:00-05:00",
}


@pytest.fixture
def feed_zip(tmp_path):
    path = tmp_path / "feed.zip"
    with zipfile.ZipFile(path, "w") as z:
        for f in FIXTURE.iterdir():
            z.write(f, f.name)
    return path


@pytest.fixture
def db(tmp_path, feed_zip):
    db_path = tmp_path / "test.sqlite"
    feed_id = import_feed(feed_zip, db_path, **SOURCE)
    conn = sqlite3.connect(db_path)
    yield conn, feed_id
    conn.close()


def count(conn, table):
    return conn.execute(f"SELECT COUNT(*) FROM {table}").fetchone()[0]


# 1. Row counts match the small feed.
def test_row_counts(db):
    conn, _ = db
    assert count(conn, "routes") == 2
    assert count(conn, "stops") == 4
    assert count(conn, "trips") == 3
    assert count(conn, "stop_times") == 7
    assert count(conn, "calendar") == 1
    assert count(conn, "calendar_dates") == 1


# 2. Empty values are NULL, not 0 or "".
def test_empty_values_stay_null(db):
    conn, _ = db
    lat, lon = conn.execute("SELECT stop_lat, stop_lon FROM stops WHERE stop_id = 'S4'").fetchone()
    assert lat is None and lon is None

    arr, dep = conn.execute(
        "SELECT arrival_time, departure_time FROM stop_times WHERE trip_id = 'T3' AND stop_id = 'S3'"
    ).fetchone()
    assert arr is None and dep is None

    # Values that are present are kept as written.
    assert conn.execute(
        "SELECT arrival_time FROM stop_times WHERE trip_id = 'T1' AND stop_id = 'S2'"
    ).fetchone()[0] == "08:15:00"


# 3. The feeds table keeps source, licence, retrieval date and valid dates.
def test_feed_source_is_recorded(db, feed_zip):
    conn, feed_id = db
    conn.row_factory = sqlite3.Row
    row = conn.execute("SELECT * FROM feeds WHERE feed_id = ?", (feed_id,)).fetchone()
    assert row["source_url"] == SOURCE["source_url"]
    assert row["licence"] == SOURCE["licence"]
    assert row["retrieved_at"] == SOURCE["retrieved_at"]
    assert row["valid_from"] == "20261101"
    assert row["valid_to"] == "20261130"
    assert row["feed_version"] == "test-1"
    assert len(row["sha256"]) == 64


# 4. A date removed in calendar_dates is not a service day.
def test_holiday_is_not_a_service_day(db):
    conn, feed_id = db
    assert active_service_ids(conn, feed_id, date(2026, 11, 20)) == {"WEEKDAY"}  # Friday
    assert active_service_ids(conn, feed_id, date(2026, 11, 23)) == set()  # holiday (Monday)
    assert active_service_ids(conn, feed_id, date(2026, 11, 22)) == set()  # Sunday
    assert active_service_ids(conn, feed_id, date(2026, 12, 1)) == set()  # after the valid dates


# 5. The feed's kana readings of stop names are kept, so names can be romanized for display.
def test_stop_readings_come_from_the_feed(db):
    from lwd.data.timetable import stop_readings

    conn, feed_id = db
    assert stop_readings(conn, feed_id) == {"Station": "えき", "Hospital": "びょういん"}
