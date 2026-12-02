"""Coarse report fields shared by resident previews and opt-in reporting.

The area mapping is the same explicit set of origin stops used by the sample
generator. An unlisted origin remains unassigned; we do not infer an area from
coordinates, an individual's address, or a stop-name substring.
"""
from __future__ import annotations

from lwd.engine.groups import STATUSES, time_band


PURPOSE_LABELS = {
    'hospital': 'Hospital visit',
    'shopping': 'Shopping',
    'office': 'Office / errands',
    'leisure': 'Leisure',
    'other': 'Other',
    'unspecified': 'Prefer not to say',
}
AREA_LABELS = {'unassigned': 'Other / unassigned area'}
ORIGIN_AREAS = {
    stop: area
    for area, stops in {
        '秋間': ('秋間公民館前', '秋間団地', '秋間小前'),
        'みのりが丘': ('みのりが丘３番街', 'みのりが丘４番街', 'みのりが丘集会所前'),
        '遠丸・城下': ('遠丸団地', '城下橋', '小間入口'),
        '原市': ('原市団地', '原市小前', '原市四丁目'),
        '磯部': ('磯部公民館', '磯部幼稚園', '下磯部さざんかタウン'),
        '松井田': ('松井田四つ角', '西松井田駅', '郷原東'),
    }.items()
    for stop in stops
}


def normalize_purpose(value):
    """The fixed reporting categories only; free text is never accepted."""
    if value is None or value == '':
        return 'unspecified'
    if not isinstance(value, str) or value not in PURPOSE_LABELS:
        raise ValueError('purpose must be one of the listed outing purposes.')
    return value


def report_summary(outing: dict, result: dict) -> dict:
    """Project a validated outing and server-calculated result to coarse fields."""
    status = result.get('status')
    if status not in STATUSES:
        raise ValueError('Report status must be a calculated outing status.')
    return {'area': ORIGIN_AREAS.get(outing['origin'], 'unassigned'),
            'purpose': normalize_purpose(outing.get('purpose')),
            'time_band': time_band(outing['earliest_departure']), 'status': status}
