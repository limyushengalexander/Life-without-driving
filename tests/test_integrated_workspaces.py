"""Authenticated scenario, explanation, grouping and evidence workflows."""
import json
from copy import deepcopy

import pytest

from test_midpoint_web import Client, FORM, OUTING, demo, hidden
from lwd.data.baseline import read_baseline


@pytest.fixture
def integrated(demo, tmp_path):
    app, store, snapshot = demo
    scenarios = tmp_path / 'scenarios'
    scenarios.mkdir()
    (scenarios / 's1-remove-ks-1135.json').write_text(json.dumps({
        'scenario_id': 's1-remove-ks-1135', 'title': 'Remove return bus',
        'changes': [{'op': 'remove_trip', 'trip_id': 'T2'}]}), encoding='utf-8')
    (scenarios / 's2-saturday-ks-1805.json').write_text(json.dumps({
        'scenario_id': 's2-saturday-ks-1805', 'title': 'Shift return bus',
        'changes': [{'op': 'shift_trip', 'trip_id': 'T2', 'minutes': 5}]}), encoding='utf-8')
    fictional = tmp_path / 'fictional'
    fictional.mkdir()
    checks = [{'check_id': f'fake-{i}', 'fictional': True, 'area': '秋間' if i < 5 else '松井田',
               'purpose': 'hospital', 'outing': deepcopy(OUTING)} for i in range(6)]
    (fictional / 'checks.json').write_text(json.dumps({'checks': checks}), encoding='utf-8')
    from lwd.web.app import make_app
    return make_app(tmp_path / 'timetable.sqlite', tmp_path / 'outings', store_path=store), store, snapshot


def test_planner_comparison_export_uses_stored_baseline_and_keeps_it_immutable(integrated):
    app, store, snapshot = integrated
    p = Client(app)
    p.login('planner')
    screen = p.request('GET', '/planner/scenarios')
    assert screen['status'] == 200
    form = {'csrf': hidden(screen['text'], 'csrf'), 'baseline_id': snapshot['baseline_id'],
            'scenario': 's1-remove-ks-1135', 'action': 'compare'}
    assert p.request('POST', '/planner/scenarios', {**form, 'baseline_id': 'stale'})['status'] == 409
    response = p.request('POST', '/planner/scenarios', form)
    assert response['status'] == 200 and 'worsened' in response['text']
    export = p.request('POST', '/planner/scenarios', {**form, 'action': 'export'})
    assert 'attachment' in dict(export['headers'])['Content-Disposition']
    data = json.loads(export['text'])
    assert data['baseline_id'] == snapshot['baseline_id']
    assert data['comparison']['counts']['worsened'] == 1
    assert data['comparison']['outings'][0]['before'] == snapshot['rows'][0]['result']
    assert data['inputs'][0]['origin'] == 'Station'
    assert data['feed']['sha256'] == snapshot['feed']['sha256']
    assert read_baseline(store) == snapshot
    assert p.request('POST', '/planner/scenarios', {**form, 'scenario': '../../secrets/demo-accounts'})['status'] == 400


def test_group_screen_and_export_hide_small_groups(integrated):
    p = Client(integrated[0])
    p.login('planner')
    screen = p.request('GET', '/planner/groups?source=sample&by=area')
    assert screen['status'] == 200 and '秋間' in screen['text']
    assert '松井田' not in screen['text'] and 'fake-' not in screen['text']
    export = p.request('GET', '/planner/groups?source=sample&by=area&export=1')
    data = json.loads(export['text'])
    assert data['groups']['hidden_groups'] == 1
    assert data['groups']['shown_checks'] == 5
    assert '松井田' not in export['text'] and 'fake-' not in export['text']
    assert data['feed']['sha256']
    assert p.request('GET', '/planner/groups?by=secret')['status'] == 400


def test_new_planner_routes_keep_roles_and_csrf(integrated):
    resident = Client(integrated[0])
    resident.login('resident-a')
    for route in ('/planner/scenarios', '/planner/groups', '/planner/export', '/planner/explain'):
        method = 'POST' if route.endswith('explain') else 'GET'
        assert resident.request(method, route)['status'] == 403
    planner = Client(integrated[0])
    planner.login('planner')
    for route in ('/planner/scenarios', '/planner/explain'):
        assert planner.request('POST', route, {})['status'] == 403


def test_resident_and_planner_explanations_have_fallback_and_keep_results(integrated):
    app, _, snapshot = integrated
    r = Client(app)
    r.login('resident-a')
    csrf = hidden(r.request('GET', '/resident')['text'], 'csrf')
    form = {**FORM, 'csrf': csrf, 'action': 'review'}
    review = r.request('POST', '/resident', form)
    form.update(action='explain', confirmation=hidden(review['text'], 'confirmation'), question='Can I get home?', lang='en')
    answer = r.request('POST', '/resident', form)
    assert answer['status'] == 200 and 'Fixed explanation' in answer['text']
    assert 'works_by_timetable' in answer['text'] and 'Calculated from the timetable' in answer['text']
    p = Client(app)
    p.login('planner')
    csrf = hidden(p.request('GET', '/planner')['text'], 'csrf')
    response = p.request('POST', '/planner/explain', {'csrf': csrf, 'baseline_id': snapshot['baseline_id'],
                                                    'question': 'Which outings fail?', 'lang': 'en'})
    assert response['status'] == 200 and 'Fixed explanation' in response['text']
    assert 'demo-case' in response['text']
    exported = json.loads(p.request('GET', '/planner/export')['text'])
    assert exported['baseline_id'] == snapshot['baseline_id']
    assert exported['rows'] == snapshot['rows']


def test_ai_is_only_called_after_confirmed_request_and_raw_errors_stay_private(demo, tmp_path):
    from lwd.web.app import make_app
    class FakeAI:
        calls = 0
        def complete(self, system, messages):
            self.calls += 1
            if self.calls == 1:
                return {'text': json.dumps({'answer': 'The result uses the published timetable.',
                                           'cited_fields': ['result.status'], 'uncertain': []})}
            raise RuntimeError('fake-secret-that-must-not-reach-html')
    ai = FakeAI()
    app = make_app(tmp_path / 'timetable.sqlite', tmp_path / 'outings', store_path=demo[1], ai=ai)
    c = Client(app)
    c.login('resident-a')
    csrf = hidden(c.request('GET', '/resident')['text'], 'csrf')
    form = {**FORM, 'csrf': csrf, 'action': 'review'}
    review = c.request('POST', '/resident', form)
    form.update(action='calculate', confirmation=hidden(review['text'], 'confirmation'))
    assert c.request('POST', '/resident', form)['status'] == 200 and ai.calls == 0
    form.update(action='explain', question='Explain the result', lang='en')
    first = c.request('POST', '/resident', form)
    assert 'AI explanation' in first['text'] and 'result.status' in first['text']
    second = c.request('POST', '/resident', form)
    assert 'Fixed explanation' in second['text'] and 'Calculated from the timetable' in second['text']
    assert 'fake-secret' not in second['text']
