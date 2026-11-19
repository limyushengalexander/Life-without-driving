"""The explicit preparation command freezes reproducible planner results."""

import json
import os
import sqlite3
import subprocess
import sys
import zipfile
from pathlib import Path

import pytest

from lwd.data.baseline import read_baseline, route_geometry
from lwd.data.gtfs_import import import_feed

ROOT = Path(__file__).resolve().parent.parent
FIXTURE = ROOT / "tests" / "fixtures" / "mini_gtfs"


@pytest.fixture
def demo_data(tmp_path):
    archive_path = tmp_path / "feed.zip"
    with zipfile.ZipFile(archive_path, "w") as archive:
        for path in FIXTURE.iterdir():
            if path.name == "trips.txt":
                archive.writestr("trips.txt", path.read_text().replace("trip_headsign", "trip_headsign,shape_id")
                                 .replace("T1,Hospital", "T1,Hospital,shape-1"))
            else:
                archive.write(path, path.name)
        archive.writestr("shapes.txt", "shape_id,shape_pt_lat,shape_pt_lon,shape_pt_sequence\n"
                          "shape-1,36.300,138.900,1\nshape-1,36.305,138.902,2\nshape-1,36.310,138.910,3\n")
    database = tmp_path / "feed.sqlite"
    feed_id = import_feed(archive_path, database, source_url="https://example.org/synthetic.zip", licence="test",
                          retrieved_at="2026-11-13T00:00:00Z")
    outings = tmp_path / "outings"
    outings.mkdir()
    value = {"outing_id": "one", "date": "2026-11-20", "origin": "Station",
             "destinations": [{"stop": "Hospital", "activity_min": 60}],
             "earliest_departure": "07:30", "return_deadline": "13:00"}
    (outings / "one.json").write_text(json.dumps(value), encoding="utf-8")
    return database, feed_id, outings, value


def command(script, *args, cwd):
    env = os.environ.copy()
    env.pop("PYTHONPATH", None)
    env["PYTHONUTF8"] = "1"
    return subprocess.run([sys.executable, str(ROOT / "scripts" / script), *map(str, args)],
                          cwd=cwd, env=env, capture_output=True, text=True, encoding="utf-8")


def test_prepare_works_from_checkout_and_persists_provenance_without_recomputing_on_read(tmp_path, demo_data):
    database, feed_id, outings, _ = demo_data
    store = tmp_path / "app.sqlite"
    args = ("--db", database, "--store", store, "--outings", outings)
    run = command("prepare_demo.py", *args, cwd=tmp_path)
    assert run.returncode == 0, run.stderr
    first = read_baseline(store)
    assert first["feed"]["feed_id"] == feed_id
    assert first["rows"][0]["result"]["status"] == "works_by_timetable"
    assert first["rows"][0]["result"]["contract_version"] == "1"
    assert first["rows"][0]["result"]["data"] == first["feed"]
    assert first["feed"]["retrieved_at"] == "2026-11-13T00:00:00Z"
    assert first["feed"]["valid_to"] == "2026-11-30"
    rerun = command("prepare_demo.py", *args, cwd=tmp_path)
    assert rerun.returncode == 0, rerun.stderr
    assert read_baseline(store) == first


def test_prepare_rejects_malformed_outing_without_replacing_a_valid_snapshot(tmp_path, demo_data):
    database, _, outings, value = demo_data
    store = tmp_path / "app.sqlite"
    args = ("--db", database, "--store", store, "--outings", outings)
    assert command("prepare_demo.py", *args, cwd=tmp_path).returncode == 0
    first = read_baseline(store)
    value["date"] = "2026-02-30"
    (outings / "one.json").write_text(json.dumps(value), encoding="utf-8")
    run = command("prepare_demo.py", *args, cwd=tmp_path)
    assert run.returncode == 2
    assert "date" in run.stderr and "Traceback" not in run.stderr
    assert read_baseline(store) == first


def test_prepare_rejects_empty_set_and_unknown_feed(tmp_path, demo_data):
    database, _, outings, _ = demo_data
    store = tmp_path / "app.sqlite"
    invalid_feed = command("prepare_demo.py", "--db", database, "--store", store, "--outings", outings,
                           "--feed-id", "missing", cwd=tmp_path)
    assert invalid_feed.returncode == 2 and "feed" in invalid_feed.stderr.lower()
    assert not store.exists()
    empty = tmp_path / "empty"
    empty.mkdir()
    empty_run = command("prepare_demo.py", "--db", database, "--store", store, "--outings", empty, cwd=tmp_path)
    assert empty_run.returncode == 2 and "outing" in empty_run.stderr.lower()
    assert not store.exists()


def test_imported_shapes_are_available_for_true_route_geometry(demo_data):
    database, feed_id, _, _ = demo_data
    with sqlite3.connect(database) as conn:
        trips = {trip["trip_id"]: trip for trip in route_geometry(conn, feed_id)}
    assert trips["T1"]["geometry_kind"] == "gtfs_shape"
    assert trips["T1"]["coordinates"][1] == [36.305, 138.902]


def test_check_command_works_from_checkout_and_rejects_invalid_dates(tmp_path, demo_data):
    database, _, outings, value = demo_data
    run = command("check_outing.py", outings / "one.json", "--db", database, cwd=tmp_path)
    assert run.returncode == 0, run.stderr
    result = json.loads(run.stdout.split("\n\n", 1)[0])
    assert result["contract_version"] == "1"
    assert result["data"]["retrieved_at"] == "2026-11-13T00:00:00Z"
    assert "Retrieved:" in run.stdout and "2026-11-30" in run.stdout
    value["date"] = "2026-02-30"
    (outings / "one.json").write_text(json.dumps(value), encoding="utf-8")
    invalid = command("check_outing.py", outings / "one.json", "--db", database, cwd=tmp_path)
    assert invalid.returncode == 2
    assert "date" in invalid.stderr and "Traceback" not in invalid.stderr


def test_serve_help_works_without_installation_and_exposes_store_and_feed_options(tmp_path):
    run = command("serve.py", "--help", cwd=tmp_path)
    assert run.returncode == 0, run.stderr
    assert "--store" in run.stdout and "--feed-id" in run.stdout
