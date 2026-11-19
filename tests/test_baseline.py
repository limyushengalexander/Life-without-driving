"""Read map/provenance data and preserve immutable baseline snapshots."""

import json
import sqlite3
import zipfile
from copy import deepcopy
from pathlib import Path

import pytest

from lwd.data.baseline import feed_metadata, read_baseline, route_geometry, stop_locations, write_baseline
from lwd.data.gtfs_import import import_feed

FIXTURE = Path(__file__).parent / "fixtures" / "mini_gtfs"


@pytest.fixture
def feed(tmp_path):
    zip_path = tmp_path / "feed.zip"
    with zipfile.ZipFile(zip_path, "w") as archive:
        for file in FIXTURE.iterdir():
            archive.write(file, file.name)
    path = tmp_path / "feed.sqlite"
    feed_id = import_feed(zip_path, path, source_url="https://example.org/fixture.zip", licence="synthetic",
                          retrieved_at="2026-11-13T16:30:00-05:00")
    conn = sqlite3.connect(path)
    yield conn, feed_id
    conn.close()


def test_metadata_retains_provenance_and_converts_valid_dates(feed):
    conn, feed_id = feed
    metadata = feed_metadata(conn, feed_id)
    assert metadata["feed_id"] == feed_id
    assert metadata["source_url"] == "https://example.org/fixture.zip"
    assert metadata["licence"] == "synthetic"
    assert metadata["retrieved_at"] == "2026-11-13T16:30:00-05:00"
    assert (metadata["valid_from"], metadata["valid_to"]) == ("2026-11-01", "2026-11-30")
    assert metadata["feed_version"] == "test-1"
    assert len(metadata["sha256"]) == 64
    conn.execute("UPDATE feeds SET valid_to = NULL WHERE feed_id = ?", (feed_id,))
    assert feed_metadata(conn, feed_id)["valid_to"] is None
    with pytest.raises(ValueError, match="feed"):
        feed_metadata(conn, "missing")


def test_stop_locations_keep_missing_coordinates_unknown_and_use_valid_poles(feed):
    conn, feed_id = feed
    locations = stop_locations(conn, feed_id)
    assert locations["Station"] == {"lat": 36.3, "lon": 138.9}
    assert locations["Market"] is None
    conn.execute("UPDATE stops SET stop_lat = 'not-a-number' WHERE stop_id = 'S1'")
    conn.execute("INSERT INTO stops (feed_id, stop_id, stop_name, stop_lat, stop_lon) VALUES (?, ?, ?, ?, ?)",
                 (feed_id, "S1B", "Station", "36.301", "138.901"))
    assert stop_locations(conn, feed_id)["Station"] == {"lat": 36.301, "lon": 138.901}
    conn.execute("UPDATE stops SET stop_lat = '91' WHERE stop_id = 'S2'")
    assert stop_locations(conn, feed_id)["Hospital"] is None


def test_geometry_has_stop_order_and_marks_missing_points_without_inventing_roads(feed):
    conn, feed_id = feed
    paths = {item["trip_id"]: item for item in route_geometry(conn, feed_id)}
    assert paths["T1"]["route_id"] == "R1"
    assert paths["T1"]["geometry_kind"] == "straight_stop_connections"
    assert paths["T1"]["coordinates"] == [[36.3, 138.9], [36.31, 138.91]]
    assert paths["T2"]["coordinates"] == [[36.31, 138.91], [36.3, 138.9]]
    assert paths["T3"]["coordinates"][-1] is None


def test_geometry_uses_published_shape_order_when_available_and_falls_back_if_incomplete(feed):
    conn, feed_id = feed
    conn.execute("ALTER TABLE trips ADD COLUMN shape_id TEXT")
    conn.execute("UPDATE trips SET shape_id = 'curve' WHERE trip_id = 'T1'")
    conn.execute("CREATE TABLE shapes (feed_id TEXT, shape_id TEXT, shape_pt_lat TEXT, shape_pt_lon TEXT, shape_pt_sequence TEXT)")
    conn.executemany("INSERT INTO shapes VALUES (?, 'curve', ?, ?, ?)", [
        (feed_id, "36.310", "138.910", "10"),
        (feed_id, "36.300", "138.900", "1"),
        (feed_id, "36.305", "138.902", "2"),
    ])
    paths = {item["trip_id"]: item for item in route_geometry(conn, feed_id)}
    assert paths["T1"]["geometry_kind"] == "gtfs_shape"
    assert paths["T1"]["coordinates"] == [[36.3, 138.9], [36.305, 138.902], [36.31, 138.91]]
    assert paths["T2"]["geometry_kind"] == "straight_stop_connections"
    conn.execute("UPDATE shapes SET shape_pt_lat = NULL WHERE shape_pt_sequence = '2'")
    fallback = {item["trip_id"]: item for item in route_geometry(conn, feed_id)}["T1"]
    assert fallback["geometry_kind"] == "straight_stop_connections"
    assert fallback["coordinates"] == [[36.3, 138.9], [36.31, 138.91]]


def rows():
    return [{"outing": {"outing_id": "t1", "date": "2026-11-20"},
             "result": {"outing_id": "t1", "status": "works_by_timetable", "data_version": "fixture test-1"}}]


def test_baseline_round_trips_idempotently_without_mutating_or_rewriting_history(tmp_path, feed):
    conn, feed_id = feed
    path = tmp_path / "nested" / "app.sqlite"
    metadata, results = feed_metadata(conn, feed_id), rows()
    before = deepcopy(results)
    first = write_baseline(path, metadata, results)
    assert first["contract_version"] == "1"
    assert first["rows"] == before
    assert first["feed"] == metadata
    assert first["created_at"]
    assert len(first["baseline_id"]) == 64
    assert write_baseline(path, dict(reversed(list(metadata.items()))), results) == first
    assert read_baseline(path) == first
    assert json.loads(json.dumps(first)) == first
    results[0]["result"]["status"] = "no_suitable_journey"
    second = write_baseline(path, metadata, results)
    assert second["baseline_id"] != first["baseline_id"]
    assert read_baseline(path) == second
    assert read_baseline(path, first["baseline_id"]) == first
    assert write_baseline(path, metadata, before) == first
    assert read_baseline(path) == second  # reusing an older snapshot does not make it newest


def test_changed_inputs_or_feed_create_new_baseline_versions(tmp_path, feed):
    conn, feed_id = feed
    path = tmp_path / "app.sqlite"
    metadata, results = feed_metadata(conn, feed_id), rows()
    first = write_baseline(path, metadata, results)
    results[0]["outing"]["date"] = "2026-11-21"
    changed_input = write_baseline(path, metadata, results)
    changed_feed = write_baseline(path, {**metadata, "feed_version": "test-2"}, results)
    assert len({first["baseline_id"], changed_input["baseline_id"], changed_feed["baseline_id"]}) == 3


def test_absent_store_or_baseline_returns_none_without_creating_database(tmp_path):
    path = tmp_path / "absent.sqlite"
    assert read_baseline(path) is None
    assert not path.exists()
    with sqlite3.connect(path) as conn:
        conn.execute("CREATE TABLE accounts (name TEXT)")
    assert read_baseline(path) is None
    write_baseline(path, {"feed_id": "fixture"}, rows())
    assert read_baseline(path, "unknown") is None
    with sqlite3.connect(path) as conn:
        assert conn.execute("SELECT name FROM sqlite_master WHERE name = 'accounts'").fetchone()
