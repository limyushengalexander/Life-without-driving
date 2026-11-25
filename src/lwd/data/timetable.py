"""Load the trips that run on one day, in a form the engine can use without touching the database.

Part of the data layer. The engine receives a DayTimetable and never opens the database itself.
"""

from __future__ import annotations

import json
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
    # route_id -> adult cash fare in yen per boarding, or None when no simple published fare applies (R3c, D-43).
    # A route missing from this dict is unknown too; neither is ever treated as 0.
    route_fares: dict[str, Optional[int]] = field(default_factory=dict)
    # Ride passes for this feed from data/fare_passes.json: {name, price_yen, route_ids (None = all), source}.
    day_passes: list[dict] = field(default_factory=list)


DEFAULT_PASSES_FILE = Path(__file__).resolve().parents[3] / "data" / "fare_passes.json"


def _has_table(conn: sqlite3.Connection, name: str) -> bool:
    return conn.execute("SELECT 1 FROM sqlite_master WHERE type = 'table' AND name = ?", (name,)).fetchone() is not None


def route_fares(conn: sqlite3.Connection, feed_id: str) -> dict[str, Optional[int]]:
    """Adult cash fare per boarding for each route, from fare_attributes and fare_rules.

    Only a simple flat fare is read: one fare per route, in JPY, with no transfer allowance (transfers = 0) and no
    origin, destination or zone condition. Anything else gives None (unknown) for that route rather than a guess.
    Without fare tables the result is empty, so every route is unknown.
    """
    if not _has_table(conn, "fare_attributes"):
        return {}
    attrs = {}
    for fare_id, price, currency, transfers in conn.execute(
        "SELECT fare_id, price, currency_type, transfers FROM fare_attributes WHERE feed_id = ?", (feed_id,)
    ):
        try:
            yen = float(price)
        except (TypeError, ValueError):
            yen = None
        simple = yen is not None and yen.is_integer() and yen >= 0 and currency == "JPY" and str(transfers) == "0"
        attrs[fare_id] = int(yen) if simple else None
    routes = [r[0] for r in conn.execute("SELECT route_id FROM routes WHERE feed_id = ?", (feed_id,))]
    if not _has_table(conn, "fare_rules"):
        # GTFS: with no fare_rules, a single fare applies to every route; several fares cannot be assigned.
        only = next(iter(attrs.values())) if len(attrs) == 1 else None
        return {route: only for route in routes}
    cols = {r[1] for r in conn.execute('PRAGMA table_info("fare_rules")')}
    conditions = [c for c in ("origin_id", "destination_id", "contains_id") if c in cols]
    found: dict[str, set] = {route: set() for route in routes}
    select = ", ".join(["fare_id", "route_id", *conditions])
    for row in conn.execute(f"SELECT {select} FROM fare_rules WHERE feed_id = ?", (feed_id,)):
        fare_id, route_id, extra = row[0], row[1], row[2:]
        if route_id is None:
            continue
        found.setdefault(route_id, set()).add(None if any(extra) else attrs.get(fare_id))
    return {route: (next(iter(v)) if len(v) == 1 else None) for route, v in found.items()}


def day_passes(path: Optional[Path], source_url: Optional[str]) -> list[dict]:
    """Passes from the hand-entered file that name this feed's source URL. A missing file means no passes."""
    if path is None or source_url is None or not Path(path).is_file():
        return []
    data = json.loads(Path(path).read_text(encoding="utf-8"))
    result = []
    for p in data.get("passes", []):
        if p.get("feed_source_url") != source_url:
            continue
        price = p.get("price_yen")
        if not isinstance(price, int) or isinstance(price, bool) or price < 0 or not p.get("source"):
            continue  # a pass without a usable price or a source is not used
        result.append({"name": p.get("name"), "price_yen": price, "route_ids": p.get("route_ids"),
                       "source": p["source"]})
    return result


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


def load_day(conn: sqlite3.Connection, feed_id: str, day: date, passes_file: Optional[Path] = DEFAULT_PASSES_FILE) -> DayTimetable:
    feed = conn.execute(
        "SELECT feed_version, valid_from, valid_to, source_url FROM feeds WHERE feed_id = ?", (feed_id,)
    ).fetchone()
    if feed is None:
        raise ValueError(f"unknown feed_id {feed_id}")
    version, valid_from, valid_to, source_url = feed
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
        route_fares=route_fares(conn, feed_id),
        day_passes=day_passes(passes_file, source_url),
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


def load_trips(conn: sqlite3.Connection, feed_id: str) -> dict[str, Trip]:
    """Every trip in the feed, whatever day it runs, by trip_id (R6: the source for adding a copied trip).

    Scenario changes are applied by the engine to a loaded DayTimetable; this only reads.
    """
    rows = conn.execute(
        """SELECT t.trip_id, t.route_id, st.stop_sequence, st.stop_id, s.stop_name,
                  st.arrival_time, st.departure_time
           FROM trips t
           JOIN stop_times st ON st.feed_id = t.feed_id AND st.trip_id = t.trip_id
           JOIN stops s ON s.feed_id = st.feed_id AND s.stop_id = st.stop_id
           WHERE t.feed_id = ?""",
        (feed_id,),
    ).fetchall()
    by_trip: dict[str, tuple[str, list[StopTime]]] = {}
    for trip_id, route_id, seq, stop_id, name, arr, dep in rows:
        by_trip.setdefault(trip_id, (route_id, []))[1].append(
            StopTime(int(seq), stop_id, name, gtfs_time_to_min(arr), gtfs_time_to_min(dep))
        )
    return {trip_id: Trip(trip_id, route_id, tuple(sorted(stops, key=lambda s: s.seq)))
            for trip_id, (route_id, stops) in by_trip.items()}
