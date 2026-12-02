"""Explicitly shared coarse outing reports, separate from private saved outings.

Callers use a verified session's user ID, never a submitted identity. Report
creation additionally checks the resident role. Planner reads expose only
groups of at least five checks for one feed identity. No raw report endpoint
or list of individual reports is provided.
"""
from __future__ import annotations

import hashlib
import json

from lwd.data.access import _connection, _utc_now
from lwd.engine.groups import AREAS, STATUSES, TIME_BANDS
from lwd.engine.inputs import validate_outing
from lwd.engine.reporting import PURPOSE_LABELS, report_summary


_SCHEMA = """
CREATE TABLE IF NOT EXISTS resident_reports (
    id INTEGER PRIMARY KEY,
    user_id INTEGER NOT NULL REFERENCES users(id) ON DELETE CASCADE,
    dedup_hash TEXT NOT NULL,
    feed_id TEXT NOT NULL,
    feed_sha256 TEXT NOT NULL,
    area TEXT NOT NULL,
    purpose TEXT NOT NULL,
    time_band TEXT NOT NULL,
    status TEXT NOT NULL CHECK (status IN ('works_by_timetable', 'no_suitable_journey', 'unable_to_determine')),
    created_at TEXT NOT NULL,
    UNIQUE (user_id, dedup_hash)
)
"""
_DIMENSIONS = {'area': (*AREAS, 'unassigned'), 'purpose': tuple(PURPOSE_LABELS), 'time_band': TIME_BANDS}
_JOURNEY_FIELDS = ('date', 'origin', 'earliest_departure', 'return_deadline', 'walk_home_min',
                   'walk_dest_min', 'max_transfers', 'budget_yen', 'max_walk_min', 'walk_min')
_DESTINATION_FIELDS = ('stop', 'activity_min', 'appointment')


def _role(conn, user_id, role):
    user = (conn.execute('SELECT role FROM users WHERE id = ?', (user_id,)).fetchone()
            if type(user_id) is int else None)
    if user is None or user['role'] != role:
        raise PermissionError('Only a ' + role + ' can ' + ('share an outing report.' if role == 'resident' else 'read grouped reports.'))


def _feed(feed_id, feed_sha256):
    if (not isinstance(feed_id, str) or not feed_id.strip() or len(feed_id) > 256
            or not isinstance(feed_sha256, str) or not feed_sha256.strip() or len(feed_sha256) > 256):
        raise ValueError('Report feed identity and checksum are required.')


def submit_report(path, user_id: int, outing: dict, result: dict, meta: dict) -> bool:
    """Share one checked input once per owner/feed; return False for a retry.

Only the explicit POST flow calls this function. It safely adds its own table
to an existing account store without rewriting accounts, baselines or saves.
Exact outing fields are used transiently for deduplication, never persisted.
"""
    normalized = validate_outing(outing)
    if not isinstance(result, dict) or not isinstance(meta, dict):
        raise ValueError('Report result and feed metadata must be objects.')
    feed_id, feed_sha256 = meta.get('feed_id'), meta.get('sha256')
    _feed(feed_id, feed_sha256)
    result_data = result.get('data')
    if (not isinstance(result_data, dict) or result_data.get('feed_id') != feed_id
            or result_data.get('sha256') != feed_sha256):
        raise ValueError('The report result does not match the selected feed identity.')
    summary = report_summary(normalized, result)
    identity = {key: normalized[key] for key in _JOURNEY_FIELDS if key in normalized}
    identity['purpose'] = summary['purpose']
    identity['destinations'] = [{key: dest[key] for key in _DESTINATION_FIELDS if key in dest}
                                for dest in normalized['destinations']]
    encoded = json.dumps([feed_id, feed_sha256, identity], sort_keys=True, ensure_ascii=False,
                         allow_nan=False, separators=(',', ':')).encode('utf-8')
    dedup_hash = hashlib.sha256(encoded).hexdigest()
    with _connection(path) as conn, conn:
        conn.execute('BEGIN IMMEDIATE')
        _role(conn, user_id, 'resident')
        conn.execute(_SCHEMA)
        cursor = conn.execute(
            'INSERT INTO resident_reports (user_id, dedup_hash, feed_id, feed_sha256, area, purpose, time_band, status, created_at) '
            'VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?) ON CONFLICT(user_id, dedup_hash) DO NOTHING',
            (user_id, dedup_hash, feed_id, feed_sha256, summary['area'], summary['purpose'],
             summary['time_band'], summary['status'], _utc_now()))
        return cursor.rowcount == 1


def get_grouped_reports(path, user_id: int, feed_id: str, feed_sha256: str, by='area') -> dict:
    """Return only suppressed, coarse aggregates for the selected feed.

Missing report storage means no reports yet. Reading does not create a table
or copy/reclassify any private saved outings. Identifiers, timestamps, exact
times/stops, raw inputs and hidden-group sizes never enter the returned value.
"""
    _feed(feed_id, feed_sha256)
    dimensions = tuple(by.split(',')) if isinstance(by, str) else tuple(by)
    if not dimensions or len(set(dimensions)) != len(dimensions) or any(d not in _DIMENSIONS for d in dimensions):
        raise ValueError('Choose grouping by area, time_band, purpose, or a combination.')
    groups = []
    with _connection(path) as conn:
        _role(conn, user_id, 'planner')
        exists = conn.execute("SELECT 1 FROM sqlite_master WHERE type='table' AND name='resident_reports'").fetchone()
        if exists:
            # Identifiers come only from the fixed allowlist above, never unchecked query text.
            columns = ', '.join(dimensions)
            counts = ', '.join("SUM(CASE WHEN status = '" + status + "' THEN 1 ELSE 0 END) AS " + status for status in STATUSES)
            groups = [dict(row) for row in conn.execute(
                f'SELECT {columns}, COUNT(*) AS checks, {counts} FROM resident_reports '
                f'WHERE feed_id = ? AND feed_sha256 = ? GROUP BY {columns}', (feed_id, feed_sha256))]
    groups.sort(key=lambda row: tuple(_DIMENSIONS[d].index(row[d]) for d in dimensions))
    shown = [row for row in groups if row['checks'] >= 5]
    return {'label': 'Counts of explicitly shared outing checks, not residents. Results are by the published timetable.',
            'source': 'resident_reports', 'by': list(dimensions), 'k': 5, 'groups': shown,
            'hidden_groups': len(groups) - len(shown), 'shown_checks': sum(row['checks'] for row in shown)}
