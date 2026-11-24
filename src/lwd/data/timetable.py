"""Load the trips that run on one day, in a form the engine can use without touching the database.

Part of the data layer. The engine receives a DayTimetable and never opens the database itself.
"""

from __future__ import annotations

import math
import sqlite3
from dataclasses import dataclass, field
from datetime import date
from pathlib import Path
from typing import Optional

from lwd.data.gtfs_import import active_service_ids


@dataclass(frozen=True)
class StopTime:
    seq: int
    stop_id: str
    stop_name: str
    arrival_min: Optional[int]  # minutes after midnight; None if missing in the data
    departure_min: Optional[int]


@dataclass(frozen=True)
class Trip:
    trip_id: str
    route_id: str
    stops: tuple[StopTime, ...]


@dataclass
class DayTimetable:
    day: date
    feed_id: str
    data_version: str
    in_valid_dates: bool
    stop_names: set[str] = field(default_factory=set)
    trips: list[Trip] = field(default_factory=list)
    # stop_id -> (latitude, longitude), or None when the feed gives no usable location. Used for the walk between
    # two poles at a transfer (D-38, D-39); a missing location is never treated as 0 m.
    stop_points: dict[str, Optional[tuple[float, float]]] = field(default_factory=dict)


def _point(lat, lon) -> Optional[tuple[float, float]]:
    try:
        latitude, longitude = float(lat), float(lon)
    except (TypeError, ValueError):
        return None
    if not (math.isfinite(latitude) and math.isfinite(longitude)):
        return None
    if not (-90 <= latitude <= 90 and -180 <= longitude <= 180):
        return None
    return latitude, longitude


def gtfs_time_to_min(value: Optional[str]) -> Optional[int]:
    """'08:15:00' -> 495. GTFS allows hours past 24 for trips after midnight. Missing stays None."""
    if value is None:
        return None
    h, m, *_ = value.split(":")
    return int(h) * 60 + int(m)


def open_database(path) -> sqlite3.Connection:
    """Open an existing database read-only. sqlite3.connect would silently create an empty file instead."""
    p = Path(path)
    if not p.is_file():
        raise FileNotFoundError(f"Database not found: {p}. Run scripts/fetch_gtfs.py first.")
    return sqlite3.connect(f"file:{p.resolve()}?mode=ro", uri=True)


def feed_ids(conn: sqlite3.Connection) -> list[str]:
    return [r[0] for r in conn.execute("SELECT feed_id FROM feeds ORDER BY feed_id")]


def load_day(conn: sqlite3.Connection, feed_id: str, day: date) -> DayTimetable:
    feed = conn.execute(
        "SELECT feed_version, valid_from, valid_to FROM feeds WHERE feed_id = ?", (feed_id,)
    ).fetchone()
    if feed is None:
        raise ValueError(f"unknown feed_id {feed_id}")
    version, valid_from, valid_to = feed
    ymd = day.strftime("%Y%m%d")
    in_valid = bool(valid_from and valid_to and valid_from <= ymd <= valid_to)

    stops = conn.execute("SELECT stop_id, stop_name, stop_lat, stop_lon FROM stops WHERE feed_id = ?", (feed_id,)).fetchall()
    names = {name for _, name, _, _ in stops if name}
    result = DayTimetable(
        day=day,
        feed_id=feed_id,
        data_version=f"{feed_id} {version or ''}".strip(),
        in_valid_dates=in_valid,
        stop_names=names,
        stop_points={stop_id: _point(lat, lon) for stop_id, _, lat, lon in stops},
    )
    if not in_valid:
        return result

    services = active_service_ids(conn, feed_id, day)
    if not services:
        return result

    marks = ",".join("?" for _ in services)
    rows = conn.execute(
        f"""SELECT t.trip_id, t.route_id, st.stop_sequence, st.stop_id, s.stop_name,
                   st.arrival_time, st.departure_time
            FROM trips t
            JOIN stop_times st ON st.feed_id = t.feed_id AND st.trip_id = t.trip_id
            JOIN stops s ON s.feed_id = st.feed_id AND s.stop_id = st.stop_id
            WHERE t.feed_id = ? AND t.service_id IN ({marks})""",
        (feed_id, *services),
    ).fetchall()

    by_trip: dict[str, tuple[str, list[StopTime]]] = {}
    for trip_id, route_id, seq, stop_id, name, arr, dep in rows:
        by_trip.setdefault(trip_id, (route_id, []))[1].append(
            StopTime(int(seq), stop_id, name, gtfs_time_to_min(arr), gtfs_time_to_min(dep))
        )
    result.trips = [
        Trip(trip_id, route_id, tuple(sorted(stops, key=lambda s: s.seq)))
        for trip_id, (route_id, stops) in sorted(by_trip.items())
    ]
    return result


def stop_name_list(conn: sqlite3.Connection, feed_id: str) -> list[str]:
    """Stop names for a pick list, so names are chosen rather than typed."""
    return [r[0] for r in conn.execute(
        "SELECT DISTINCT stop_name FROM stops WHERE feed_id = ? AND stop_name IS NOT NULL ORDER BY stop_name",
        (feed_id,),
    )]


def stop_readings(conn: sqlite3.Connection, feed_id: str) -> dict[str, str]:
    """Stop name -> its official kana reading (GTFS-JP translations, language ja-Hrkt). Empty if the feed has none."""
    if not conn.execute("SELECT name FROM sqlite_master WHERE name = 'translations'").fetchone():
        return {}
    rows = conn.execute(
        """SELECT DISTINCT s.stop_name, t.translation
           FROM translations t JOIN stops s ON s.feed_id = t.feed_id AND s.stop_id = t.record_id
           WHERE t.feed_id = ? AND t.table_name = 'stops' AND t.field_name = 'stop_name'
             AND t.language = 'ja-Hrkt' AND t.translation IS NOT NULL""",
        (feed_id,),
    )
    return {name: reading for name, reading in rows if name}
