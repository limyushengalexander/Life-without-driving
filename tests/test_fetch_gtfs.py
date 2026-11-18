"""Tests for scripts/fetch_gtfs.py --from-disk: re-import a downloaded feed without downloading it again.

The source, licence and retrieval date come from the manifest written at download time, so they do not change.
The zip must match the hash in the manifest; otherwise nothing is imported.
"""

import hashlib
import json
import sqlite3
import subprocess
import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRIPT = ROOT / "scripts" / "fetch_gtfs.py"
FIXTURE = Path(__file__).parent / "fixtures" / "mini_gtfs"


def make_raw(tmp_path, *, sha=None, manifest=True):
    raw = tmp_path / "raw" / "annaka"
    raw.mkdir(parents=True)
    zip_path = raw / "feed.zip"
    with zipfile.ZipFile(zip_path, "w") as z:
        for f in FIXTURE.iterdir():
            z.write(f, f.name)
    if manifest:
        (raw / "manifest.json").write_text(json.dumps({
            "source_url": "https://example.org/feed.zip",
            "licence": "test",
            "retrieved_at": "2026-11-13T21:12:44+00:00",
            "file": "feed.zip",
            "sha256": sha or hashlib.sha256(zip_path.read_bytes()).hexdigest(),
        }))
    return tmp_path / "raw"


def run(*args):
    return subprocess.run([sys.executable, str(SCRIPT), *map(str, args)], capture_output=True, text=True)


def test_from_disk_keeps_the_retrieval_date_and_imports_translations(tmp_path):
    raw = make_raw(tmp_path)
    db = tmp_path / "lwd.sqlite"
    p = run("--from-disk", "--raw-dir", raw, "--db", db)
    assert p.returncode == 0, p.stderr
    conn = sqlite3.connect(db)
    assert conn.execute("SELECT retrieved_at, source_url FROM feeds").fetchall() == [
        ("2026-11-13T21:12:44+00:00", "https://example.org/feed.zip")
    ]
    assert conn.execute("SELECT COUNT(*) FROM translations").fetchone()[0] == 2
    conn.close()


def test_from_disk_without_a_manifest_stops_with_a_message(tmp_path):
    raw = make_raw(tmp_path, manifest=False)
    p = run("--from-disk", "--raw-dir", raw, "--db", tmp_path / "lwd.sqlite")
    assert p.returncode != 0
    assert "manifest" in p.stderr.lower()
    assert not (tmp_path / "lwd.sqlite").exists()


def test_from_disk_refuses_a_zip_that_does_not_match_the_manifest(tmp_path):
    raw = make_raw(tmp_path, sha="0" * 64)
    p = run("--from-disk", "--raw-dir", raw, "--db", tmp_path / "lwd.sqlite")
    assert p.returncode != 0
    assert "sha256" in p.stderr.lower()
    assert not (tmp_path / "lwd.sqlite").exists()
