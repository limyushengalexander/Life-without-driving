"""R1: import a fixed-route GTFS feed into SQLite.

This is part of the data layer. Only the data layer reads from or writes to storage.

Rules:
- Every value is stored as text, exactly as written in the feed. Empty values become NULL, never 0 or "".
- Each row carries a feed_id, so several feeds (or several versions of one feed) can sit in one database.
- The feeds table records where the data came from: source URL, licence, retrieval time, file hash and the dates
  the timetable is valid for.
"""

from __future__ import annotations

import csv
import hashlib
import io
import sqlite3
import zipfile
from datetime import date
from pathlib import Path
from typing import Optional

GTFS_TABLES = [
    "agency", "routes", "stops", "trips", "stop_times", "calendar", "calendar_dates", "feed_info", "translations", "shapes",
    "fare_attributes", "fare_rules",
]

WEEKDAYS = ["monday", "tuesday", "wednesday", "thursday", "friday", "saturday", "sunday"]

FEEDS_SCHEMA = """
CREATE TABLE IF NOT EXISTS feeds (
    feed_id      TEXT PRIMARY KEY,
    source_url   TEXT NOT NULL,
    licence      TEXT NOT NULL,
    retrieved_at TEXT NOT NULL,
    sha256       TEXT NOT NULL,
    feed_version TEXT,
    valid_from   TEXT,
    valid_to     TEXT,
    imported_at  TEXT NOT NULL DEFAULT (datetime('now'))
)
"""


def _sha256(path: Path) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def _read_csv(z: zipfile.ZipFile, name: str) -> Optional[tuple[list[str], list[list[Optional[str]]]]]:
    """Return (header, rows) for a file in the zip, or None if the file is not there."""
    if name not in z.namelist():
        return None
    text = z.read(name).decode("utf-8-sig")
    reader = csv.reader(io.StringIO(text))
    header = [h.strip() for h in next(reader)]
    rows = []
    for raw in reader:
        if not any(cell.strip() for cell in raw):
            continue  # skip blank lines
        row = [cell.strip() or None for cell in raw]  # empty -> NULL
        row += [None] * (len(header) - len(row))  # short rows -> NULL
        rows.append(row[: len(header)])
    return header, rows


def _ensure_table(conn: sqlite3.Connection, table: str, header: list[str]) -> None:
    """Create the table if needed, and add any columns this feed has that the table lacks."""
    conn.execute(f'CREATE TABLE IF NOT EXISTS "{table}" (feed_id TEXT NOT NULL)')
    existing = {r[1] for r in conn.execute(f'PRAGMA table_info("{table}")')}
    for col in header:
        if col not in existing:
            conn.execute(f'ALTER TABLE "{table}" ADD COLUMN "{col}" TEXT')


def _valid_dates(conn: sqlite3.Connection, feed_id: str) -> tuple[Optional[str], Optional[str]]:
    """Valid dates from feed_info if given, otherwise from the calendar."""
    row = None
    if conn.execute("SELECT name FROM sqlite_master WHERE name = 'feed_info'").fetchone():
        cols = {r[1] for r in conn.execute("PRAGMA table_info(feed_info)")}
        if {"feed_start_date", "feed_end_date"} <= cols:
            row = conn.execute(
                "SELECT feed_start_date, feed_end_date FROM feed_info WHERE feed_id = ?", (feed_id,)
            ).fetchone()
    if row and row[0] and row[1]:
        return row[0], row[1]
    if conn.execute("SELECT name FROM sqlite_master WHERE name = 'calendar'").fetchone():
        row = conn.execute(
            "SELECT MIN(start_date), MAX(end_date) FROM calendar WHERE feed_id = ?", (feed_id,)
        ).fetchone()
        if row:
            return row[0], row[1]
    return None, None


def import_feed(
    zip_path: Path,
    db_path: Path,
    *,
    source_url: str,
    licence: str,
    retrieved_at: str,
    feed_id: Optional[str] = None,
) -> str:
    """Import a GTFS zip into SQLite and return its feed_id.

    feed_id defaults to the first 12 characters of the file hash, so the same file always gets the same id.
    Importing a file that is already in the database replaces its rows.
    """
    zip_path = Path(zip_path)
    sha = _sha256(zip_path)
    feed_id = feed_id or sha[:12]

    conn = sqlite3.connect(db_path)
    try:
        with conn:
            conn.execute(FEEDS_SCHEMA)
            with zipfile.ZipFile(zip_path) as z:
                for table in GTFS_TABLES:
                    data = _read_csv(z, f"{table}.txt")
                    if data is None:
                        continue
                    header, rows = data
                    _ensure_table(conn, table, header)
                    conn.execute(f'DELETE FROM "{table}" WHERE feed_id = ?', (feed_id,))
                    cols = ", ".join(f'"{c}"' for c in ["feed_id", *header])
                    marks = ", ".join("?" for _ in range(len(header) + 1))
                    conn.executemany(
                        f'INSERT INTO "{table}" ({cols}) VALUES ({marks})',
                        ([feed_id, *row] for row in rows),
                    )

            version = None
            if conn.execute("SELECT name FROM sqlite_master WHERE name = 'feed_info'").fetchone():
                cols = {r[1] for r in conn.execute("PRAGMA table_info(feed_info)")}
                if "feed_version" in cols:
                    r = conn.execute("SELECT feed_version FROM feed_info WHERE feed_id = ?", (feed_id,)).fetchone()
                    version = r[0] if r else None
            valid_from, valid_to = _valid_dates(conn, feed_id)

            conn.execute(
                """INSERT OR REPLACE INTO feeds
                   (feed_id, source_url, licence, retrieved_at, sha256, feed_version, valid_from, valid_to)
                   VALUES (?, ?, ?, ?, ?, ?, ?, ?)""",
                (feed_id, source_url, licence, retrieved_at, sha, version, valid_from, valid_to),
            )
    finally:
        conn.close()
    return feed_id


def active_service_ids(conn: sqlite3.Connection, feed_id: str, day: date) -> set[str]:
    """Service ids that run on a given day: calendar weekday rules, then calendar_dates additions and removals."""
    ymd = day.strftime("%Y%m%d")
    weekday = WEEKDAYS[day.weekday()]
    active: set[str] = set()

    if conn.execute("SELECT name FROM sqlite_master WHERE name = 'calendar'").fetchone():
        rows = conn.execute(
            f'SELECT service_id FROM calendar WHERE feed_id = ? AND "{weekday}" = \'1\' '
            "AND start_date <= ? AND end_date >= ?",
            (feed_id, ymd, ymd),
        )
        active = {r[0] for r in rows}

    if conn.execute("SELECT name FROM sqlite_master WHERE name = 'calendar_dates'").fetchone():
        for service_id, exception_type in conn.execute(
            "SELECT service_id, exception_type FROM calendar_dates WHERE feed_id = ? AND date = ?",
            (feed_id, ymd),
        ):
            if exception_type == "1":
                active.add(service_id)
            elif exception_type == "2":
                active.discard(service_id)

    return active
