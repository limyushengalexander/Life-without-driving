"""Tests for the command that checks one outing from a file (R3 decision log, 2026-11-18).

The command is scripts/check_outing.py. It reads an outing file, loads that day's timetable through the data layer,
runs the engine and prints the result. Any result exits 0; only a command that cannot run exits non-zero.
"""

import json
import os
import subprocess
import sys
import zipfile
from pathlib import Path

import pytest

from lwd.data.gtfs_import import import_feed
from lwd.data.outings import load_outing

ROOT = Path(__file__).resolve().parent.parent
FIXTURE = Path(__file__).parent / "fixtures" / "mini_gtfs"
SCRIPT = ROOT / "scripts" / "check_outing.py"
REAL_DB = ROOT / "data" / "lwd.sqlite"
needs_real_data = pytest.mark.skipif(not REAL_DB.exists(), reason="run scripts/fetch_gtfs.py first")


@pytest.fixture
def mini_db_path(tmp_path):
    zip_path = tmp_path / "feed.zip"
    with zipfile.ZipFile(zip_path, "w") as z:
        for f in FIXTURE.iterdir():
            z.write(f, f.name)
    db_path = tmp_path / "test.sqlite"
    import_feed(zip_path, db_path, source_url="https://example.org/", licence="test",
                retrieved_at="2026-11-13T00:00:00Z")
    return db_path


def write_outing(tmp_path, **overrides):
    o = {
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
    o.update(overrides)
    path = tmp_path / "outing.json"
    path.write_text(json.dumps(o, ensure_ascii=False))
    return path


def run_command(*args, env=None):
    return subprocess.run([sys.executable, str(SCRIPT), *map(str, args)], capture_output=True, text=True,
                          encoding="utf-8", env=env)


def result_of(stdout):
    """The command prints the result JSON first, then a blank line, then plain lines."""
    return json.loads(stdout.split("\n\n", 1)[0])


# 1
def test_outing_that_works_prints_result_and_exits_0(tmp_path, mini_db_path):
    p = run_command(write_outing(tmp_path), "--db", mini_db_path)
    assert p.returncode == 0, p.stderr
    assert result_of(p.stdout)["status"] == "works_by_timetable"


# 2
def test_unknown_stop_is_a_result_not_an_error(tmp_path, mini_db_path):
    p = run_command(write_outing(tmp_path, origin="Nowhere"), "--db", mini_db_path)
    assert p.returncode == 0, p.stderr
    r = result_of(p.stdout)
    assert (r["status"], r["reason_code"]) == ("unable_to_determine", "unknown_stop")


# 3
def test_missing_database_exits_non_zero_with_a_message(tmp_path):
    p = run_command(write_outing(tmp_path), "--db", tmp_path / "no-such.sqlite")
    assert p.returncode != 0
    assert "database" in p.stderr.lower()


# 4
def test_outing_files_match_the_hand_checked_outings():
    """The files in outings/ must say the same as the hand-checked tests in test_journey.py."""
    common = {
        "origin": "みのりが丘３番街",
        "destinations": [{"stop": "ベイシアモール入口", "activity_min": 60}],
        "walk_home_min": 0,
        "walk_dest_min": 0,
        "max_transfers": 0,
    }
    expected = {
        "hc-001": {"date": "2026-11-17", "earliest_departure": "09:00", "return_deadline": "13:00"},
        "hc-002": {"date": "2026-11-14", "earliest_departure": "15:30", "return_deadline": "20:00"},
    }
    for outing_id, fields in expected.items():
        o = load_outing(ROOT / "outings" / f"{outing_id}.json")
        assert o["outing_id"] == outing_id
        for key, value in {**common, **fields}.items():
            assert o[key] == value, (outing_id, key)


# Run the two hand-checked outings through the command on the real data.
@needs_real_data
def test_command_on_real_data_matches_hand_checked_outing_1():
    p = run_command(ROOT / "outings" / "hc-001.json", "--db", REAL_DB)
    assert p.returncode == 0, p.stderr
    r = result_of(p.stdout)
    assert r["status"] == "works_by_timetable"
    assert (r["outward"]["depart"], r["outward"]["arrive"]) == ("09:18", "09:47")
    assert (r["return"]["depart"], r["return"]["arrive"]) == ("12:07", "12:28")


@needs_real_data
def test_command_on_real_data_matches_hand_checked_outing_2():
    p = run_command(ROOT / "outings" / "hc-002.json", "--db", REAL_DB)
    assert p.returncode == 0, p.stderr
    r = result_of(p.stdout)
    assert (r["status"], r["reason_code"]) == ("no_suitable_journey", "return_after_last_departure")


@needs_real_data
def test_plain_lines_show_romanized_stop_names_with_the_switch():
    p = run_command(ROOT / "outings" / "hc-001.json", "--db", REAL_DB, "--romaji")
    plain = p.stdout.split("\n\n", 1)[1]
    assert "Minorigaoka 3 bangai (みのりが丘３番街)" in plain


@needs_real_data
def test_plain_lines_are_japanese_only_by_default():
    p = run_command(ROOT / "outings" / "hc-001.json", "--db", REAL_DB)
    assert "みのりが丘３番街" in p.stdout
    assert "Minorigaoka" not in p.stdout


def test_japanese_output_works_when_the_process_starts_with_windows_legacy_encoding(tmp_path, mini_db_path):
    path = write_outing(tmp_path)
    outing = json.loads(path.read_text(encoding="utf-8"))
    outing["origin"] = "未登録の停留所"
    path.write_text(json.dumps(outing, ensure_ascii=False), encoding="utf-8")
    env = os.environ.copy()
    env.update(PYTHONUTF8="0", PYTHONIOENCODING="cp1252")
    run = run_command(path, "--db", mini_db_path, env=env)
    assert run.returncode == 0, run.stderr
    assert result_of(run.stdout)["status"] == "unable_to_determine"
    assert "未登録の停留所" in result_of(run.stdout)["reason"]
    assert "未登録の停留所" in run.stdout.split("\n\n", 1)[1]
