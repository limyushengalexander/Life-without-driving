"""Provenance, schematic map data, and immutable versioned planner baselines.

Only this data layer opens the baseline store. Computing results is the caller's job:
write_baseline is an explicit preparation action, never a side effect of read_baseline.
Version 1 snapshots contain baseline_id, contract_version, created_at, feed and rows.
Each row contains an outing and its engine result; no private resident account data
belongs here. Map coordinates are published stop poles, not verified walking links.
"""

from __future__ import annotations

import hashlib
import json
import math
import sqlite3
from datetime import datetime, timezone
from pathlib import Path

from lwd.engine.inputs import CONTRACT_VERSION

_TABLE = "planner_baselines"
_SCHEMA = """CREATE TABLE IF NOT EXISTS planner_baselines (
    baseline_id TEXT PRIMARY KEY,
    created_at TEXT NOT NULL,
    snapshot_json TEXT NOT NULL
)"""


def _iso_date(value):
    if not value:
        return None
    try:
        return datetime.strptime(value, "%Y%m%d").date().isoformat()
    except (TypeError, ValueError):
        return None


def feed_metadata(conn: sqlite3.Connection, feed_id: str) -> dict:
    """Return the feed's source metadata; missing/invalid validity dates stay unknown."""
    keys = ("feed_id", "source_url", "licence", "retrieved_at", "valid_from", "valid_to", "sha256", "feed_version")
    row = conn.execute(
        "SELECT feed_id, source_url, licence, retrieved_at, valid_from, valid_to, sha256, feed_version "
        "FROM feeds WHERE feed_id = ?", (feed_id,),
    ).fetchone()
    if row is None:
        raise ValueError(f"Unknown feed_id: {feed_id}")
    result = dict(zip(keys, row))
    for key in ("valid_from", "valid_to"):
        result[key] = _iso_date(result[key])
    return result


def _point(lat, lon):
    if lat is None or lon is None or lat == "" or lon == "":
        return None
    try:
        latitude, longitude = float(lat), float(lon)
    except (TypeError, ValueError):
        return None
    if not (math.isfinite(latitude) and math.isfinite(longitude)):
        return None
    if not (-90 <= latitude <= 90 and -180 <= longitude <= 180):
        return None
    return {"lat": latitude, "lon": longitude}


def _coordinate_columns(conn: sqlite3.Connection) -> tuple[str, str]:
    columns = {row[1] for row in conn.execute("PRAGMA table_info(stops)")}
    return tuple(f"s.{name}" if name in columns else "NULL" for name in ("stop_lat", "stop_lon"))


def stop_locations(conn: sqlite3.Connection, feed_id: str) -> dict:
    """Name -> representative published pole {lat, lon}, or None.

    For names shared by multiple poles, use the first valid pole in stop_id order.
    No missing coordinates become zero, and no location is inferred from nearby stops.
    """
    lat, lon = _coordinate_columns(conn)
    locations = {}
    for name, latitude, longitude in conn.execute(
        f"SELECT s.stop_name, {lat}, {lon} FROM stops s "
        "WHERE s.feed_id = ? ORDER BY s.stop_name, s.stop_id", (feed_id,),
    ):
        if not name:
            continue
        locations.setdefault(name, None)
        if locations[name] is None:
            locations[name] = _point(latitude, longitude)
    return locations


def route_geometry(conn: sqlite3.Connection, feed_id: str) -> list[dict]:
    """Return published GTFS shapes when available, otherwise schematic stop connections.

    coordinates are [latitude, longitude] in numerical stop_sequence order. A missing
    coordinate is None: renderers must break the line there rather than bridge a gap.
    The view includes published trips across service days, not live running vehicles.
    """
    lat, lon = _coordinate_columns(conn)
    trip_columns = {row[1] for row in conn.execute("PRAGMA table_info(trips)")}
    shape_column = "t.shape_id" if "shape_id" in trip_columns else "NULL"
    shape_columns = {row[1] for row in conn.execute("PRAGMA table_info(shapes)")}
    shapes = {}
    if {"feed_id", "shape_id", "shape_pt_lat", "shape_pt_lon", "shape_pt_sequence"} <= shape_columns:
        for shape_id, latitude, longitude in conn.execute(
            "SELECT shape_id, shape_pt_lat, shape_pt_lon FROM shapes WHERE feed_id = ? "
            "ORDER BY shape_id, CAST(shape_pt_sequence AS INTEGER)", (feed_id,),
        ):
            point = _point(latitude, longitude)
            shapes.setdefault(shape_id, []).append([point["lat"], point["lon"]] if point else None)
    records = conn.execute(
        f"""SELECT t.route_id, t.trip_id, {lat}, {lon}, {shape_column}
            FROM trips t JOIN stop_times st ON st.feed_id = t.feed_id AND st.trip_id = t.trip_id
            LEFT JOIN stops s ON s.feed_id = st.feed_id AND s.stop_id = st.stop_id
            WHERE t.feed_id = ?
            ORDER BY t.route_id, t.trip_id, CAST(st.stop_sequence AS INTEGER), st.stop_id""",
        (feed_id,),
    )
    trips = {}
    trip_shapes = {}
    for route_id, trip_id, latitude, longitude, shape_id in records:
        trip = trips.setdefault((route_id, trip_id), {
            "route_id": route_id, "trip_id": trip_id,
            "geometry_kind": "straight_stop_connections", "coordinates": [],
        })
        point = _point(latitude, longitude)
        trip["coordinates"].append([point["lat"], point["lon"]] if point is not None else None)
        trip_shapes[(route_id, trip_id)] = shape_id
    for key, trip in trips.items():
        coordinates = shapes.get(trip_shapes[key], [])
        if len(coordinates) >= 2 and all(point is not None for point in coordinates):
            trip["geometry_kind"] = "gtfs_shape"
            trip["coordinates"] = coordinates
    return list(trips.values())


def _canonical(value) -> str:
    return json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(",", ":"), allow_nan=False)


def write_baseline(path: Path | str, feed_metadata: dict, rows: list[dict]) -> dict:
    """Store computed results as a new immutable snapshot, or return an identical one.

    Identity includes the input rows, calculated results, full feed metadata and contract
    version. created_at is excluded. A duplicate neither rewrites history nor changes
    which distinct snapshot was most recently created. Other app tables are untouched.
    """
    if not isinstance(feed_metadata, dict) or not feed_metadata.get("feed_id"):
        raise ValueError("feed_metadata must include a feed_id.")
    if not isinstance(rows, list) or any(
        not isinstance(row, dict) or not isinstance(row.get("outing"), dict)
        or not isinstance(row.get("result"), dict) for row in rows
    ):
        raise ValueError("rows must be a list of objects containing outing and result objects.")
    content = {"contract_version": CONTRACT_VERSION, "feed": feed_metadata, "rows": rows}
    serialized = _canonical(content)
    baseline_id = hashlib.sha256(serialized.encode("utf-8")).hexdigest()
    snapshot = json.loads(serialized)
    snapshot.update(baseline_id=baseline_id, created_at=datetime.now(timezone.utc).isoformat(timespec="microseconds"))
    store_path = Path(path)
    store_path.parent.mkdir(parents=True, exist_ok=True)
    conn = sqlite3.connect(store_path)
    try:
        with conn:
            conn.execute(_SCHEMA)
            conn.execute(
                "INSERT OR IGNORE INTO planner_baselines (baseline_id, created_at, snapshot_json) VALUES (?, ?, ?)",
                (baseline_id, snapshot["created_at"], _canonical(snapshot)),
            )
            saved = conn.execute("SELECT snapshot_json FROM planner_baselines WHERE baseline_id = ?", (baseline_id,)).fetchone()
        return json.loads(saved[0])
    finally:
        conn.close()


def read_baseline(path: Path | str, baseline_id: str | None = None) -> dict | None:
    """Read one snapshot, or the latest inserted snapshot; absent data returns None.

    This function never creates a database, updates a snapshot, or computes outings.
    """
    store_path = Path(path)
    if not store_path.is_file():
        return None
    conn = sqlite3.connect(store_path.resolve().as_uri() + "?mode=ro", uri=True)
    try:
        if not conn.execute("SELECT name FROM sqlite_master WHERE type = 'table' AND name = ?", (_TABLE,)).fetchone():
            return None
        if baseline_id is None:
            row = conn.execute("SELECT snapshot_json FROM planner_baselines ORDER BY rowid DESC LIMIT 1").fetchone()
        else:
            row = conn.execute("SELECT snapshot_json FROM planner_baselines WHERE baseline_id = ?", (baseline_id,)).fetchone()
        return json.loads(row[0]) if row else None
    finally:
        conn.close()
