"""Opt-in report storage never turns private saves into planner records."""
from copy import deepcopy
import json
import sqlite3

import pytest

from lwd.data import access
from lwd.data.reports import get_grouped_reports, submit_report
from lwd.engine.inputs import validate_outing
from lwd.engine.reporting import PURPOSE_LABELS, report_summary


META = {'feed_id': 'feed-a', 'sha256': 'a' * 64}


def outing(**changes):
    return {'outing_id': 'private-reference', 'origin': '秋間小前', 'date': '2026-11-20',
            'destinations': [{'stop': '碓氷病院前', 'activity_min': 60}],
            'earliest_departure': '07:30', 'return_deadline': '13:00', 'purpose': 'hospital', **changes}


def result(status='works_by_timetable', meta=META):
    return {'status': status, 'data': meta, 'reason': 'Detailed private journey result.'}


@pytest.fixture
def store(tmp_path):
    path = tmp_path / 'app.sqlite'
    access.init_store(path)
    resident = access.create_user(path, 'resident-a', 'fictional-test-password', 'resident')
    planner = access.create_user(path, 'planner', 'fictional-test-password', 'planner')
    return path, resident, planner


def test_read_is_empty_without_creating_schema_or_reading_private_saved_outings(store):
    path, resident, planner = store
    access.save_outing(path, resident, outing(), result())
    before = path.read_bytes()
    groups = get_grouped_reports(path, planner, META['feed_id'], META['sha256'])
    assert groups['groups'] == [] and groups['hidden_groups'] == 0 and groups['shown_checks'] == 0
    assert groups['source'] == 'resident_reports'
    assert path.read_bytes() == before
    with sqlite3.connect(path) as conn:
        assert not conn.execute("SELECT name FROM sqlite_master WHERE name='resident_reports'").fetchone()


def test_report_is_minimal_idempotent_and_not_a_private_save(store):
    path, resident, planner = store
    source, checked = outing(), result()
    before = deepcopy(source)
    assert submit_report(path, resident, source, checked, META) is True
    assert submit_report(path, resident, source, checked, META) is False
    equivalent = validate_outing(source)
    equivalent.update(outing_id='different-id', expected={'status': 'fake'}, about='private marker')
    equivalent['destinations'][0]['reference'] = 'private destination note'
    assert submit_report(path, resident, equivalent, checked, META) is False
    assert source == before and access.list_saved_outings(path, resident) == []
    with sqlite3.connect(path) as conn:
        conn.row_factory = sqlite3.Row
        rows = [dict(row) for row in conn.execute('SELECT * FROM resident_reports')]
    assert len(rows) == 1
    serialized = json.dumps(rows, ensure_ascii=False)
    for private in ('private-reference', '秋間小前', '碓氷病院前', '2026-11-20', '07:30', 'Detailed private'):
        assert private not in serialized
    assert rows[0]['purpose'] == 'hospital' and rows[0]['time_band'] == 'morning'
    assert rows[0]['area'] == '秋間' and rows[0]['status'] == 'works_by_timetable'
    assert get_grouped_reports(path, planner, META['feed_id'], META['sha256'])['groups'] == []


def test_five_reports_show_suppressed_groups_do_not_leak_and_unknown_stays_unknown(store):
    path, resident, planner = store
    for i, status in enumerate(['works_by_timetable'] * 2 + ['no_suitable_journey'] * 2 + ['unable_to_determine']):
        submit_report(path, resident, outing(date=f'2026-11-{20+i}'), result(status), META)
    submit_report(path, resident, outing(origin='a private unassigned stop', purpose='shopping'), result(), META)
    groups = get_grouped_reports(path, planner, META['feed_id'], META['sha256'], 'area,purpose')
    assert groups['shown_checks'] == 5 and groups['hidden_groups'] == 1
    assert groups['groups'] == [{'area': '秋間', 'purpose': 'hospital', 'checks': 5,
                                 'works_by_timetable': 2, 'no_suitable_journey': 2, 'unable_to_determine': 1}]
    serialized = json.dumps(groups, ensure_ascii=False)
    assert 'shopping' not in serialized and 'unassigned' not in serialized
    assert 'user_id' not in serialized and 'dedup' not in serialized
    assert get_grouped_reports(path, planner, META['feed_id'], 'b' * 64)['shown_checks'] == 0
    assert get_grouped_reports(path, planner, 'different-feed', META['sha256'])['shown_checks'] == 0


def test_data_layer_enforces_roles_before_creating_schema(store):
    path, resident, planner = store
    with pytest.raises(PermissionError):
        submit_report(path, planner, outing(), result(), META)
    with pytest.raises(PermissionError):
        submit_report(path, 999999, outing(), result(), META)
    with pytest.raises(PermissionError):
        get_grouped_reports(path, resident, META['feed_id'], META['sha256'])
    with pytest.raises(PermissionError):
        get_grouped_reports(path, 999999, META['feed_id'], META['sha256'])
    with sqlite3.connect(path) as conn:
        assert not conn.execute("SELECT name FROM sqlite_master WHERE name='resident_reports'").fetchone()


def test_rejects_invalid_status_mismatched_feed_and_unsafe_grouping(store):
    path, resident, planner = store
    with pytest.raises(ValueError, match='status'):
        submit_report(path, resident, outing(), result('invented'), META)
    with pytest.raises(ValueError, match='feed'):
        submit_report(path, resident, outing(), result(meta={'feed_id': 'other', 'sha256': META['sha256']}), META)
    with pytest.raises(ValueError, match='feed'):
        submit_report(path, resident, outing(), result(), {'feed_id': 'feed-a'})
    for by in ('user_id', 'area,area', 'purpose; DROP TABLE users', ''):
        with pytest.raises(ValueError):
            get_grouped_reports(path, planner, META['feed_id'], META['sha256'], by)


def test_purpose_is_optional_allowlisted_and_does_not_mutate_input():
    original = outing()
    del original['purpose']
    assert 'purpose' not in validate_outing(original)
    for purpose in PURPOSE_LABELS:
        assert validate_outing(outing(purpose=purpose))['purpose'] == purpose
    for purpose in ('', None):
        assert validate_outing(outing(purpose=purpose))['purpose'] == 'unspecified'
    for purpose in ('diagnosis', '<script>', ['hospital'], True):
        with pytest.raises(ValueError, match='purpose'):
            validate_outing(outing(purpose=purpose))
    assert 'purpose' not in original


def test_preview_uses_fixed_buckets_without_guessing_unknown_origin():
    assert report_summary(outing(), result()) == {'area': '秋間', 'purpose': 'hospital',
                                                 'time_band': 'morning', 'status': 'works_by_timetable'}
    assert report_summary(outing(origin='Unknown stop', purpose=None), result('unable_to_determine')) == {
        'area': 'unassigned', 'purpose': 'unspecified', 'time_band': 'morning', 'status': 'unable_to_determine'}
