"""The simpler screens must preserve separate datasets and downloadable evidence."""
import json

import pytest

from lwd.data.baseline import read_baseline
from test_midpoint_web import Client, demo, hidden
from test_integrated_workspaces import integrated


def test_analytics_shows_reference_and_grouped_checks_without_merging_them(integrated):
    app, store, snapshot = integrated
    planner = Client(app)
    planner.login('planner')
    response = planner.request('GET', '/planner?source=sample')
    assert response['status'] == 200
    assert '<h1>Transport analytics</h1>' in response['text']
    assert "id='reference-outings'" in response['text']
    assert "id='area-patterns'" in response['text']
    assert 'demo-case' in response['text']
    assert '5 checks shown' in response['text'] and '1 group hidden' in response['text']
    assert 'These checks are separate from the reference baseline.' in response['text']
    assert 'Private saved outings are kept separately and do not update these counts.' in response['text']
    assert '秋間' in response['text']
    assert '松井田' not in response['text']  # The one-check group remains suppressed.
    assert read_baseline(store) == snapshot


def test_options_and_custom_changes_require_planner_role_csrf_and_current_baseline(integrated):
    app, store, snapshot = integrated
    resident = Client(app)
    resident.login('resident-a')
    assert resident.request('GET', '/planner/options')['status'] == 403
    planner = Client(app)
    planner.login('planner')
    assert planner.request('POST', '/planner/options', {})['status'] == 403
    screen = planner.request('GET', '/planner/options')
    assert screen['status'] == 200
    form = {'csrf': hidden(screen['text'], 'csrf'), 'baseline_id': snapshot['baseline_id'],
            'trip_id': 'T2', 'max_shift': '5', 'action': 'export'}
    assert planner.request('POST', '/planner/options', {**form, 'baseline_id': 'stale'})['status'] == 409
    assert planner.request('POST', '/planner/options', {**form, 'trip_id': '../secret'})['status'] == 400
    response = planner.request('POST', '/planner/options', form)
    assert response['status'] == 200
    bundle = json.loads(response['text'])
    assert bundle['candidate_count'] == 4
    assert bundle['baseline_id'] == snapshot['baseline_id']
    assert all(item['evidence']['inputs'][0]['origin'] == 'Station' for item in bundle['candidates'])
    custom = {**form, 'scenario': 'custom', 'operation': 'shift_trip', 'minutes': '5'}
    response = planner.request('POST', '/planner/scenarios', custom)
    assert response['status'] == 200
    evidence = json.loads(response['text'])
    assert evidence['scenario']['changes'] == [{'op': 'shift_trip', 'trip_id': 'T2', 'minutes': 5}]
    assert evidence['baseline_id'] == snapshot['baseline_id']
    assert planner.request('POST', '/planner/scenarios', {**custom, 'minutes': '61'})['status'] == 400
    assert read_baseline(store) == snapshot


def test_ranked_option_explanation_calls_ai_only_after_authorized_explicit_request(integrated, tmp_path):
    from lwd.web.app import make_app

    class FakeAI:
        calls = 0

        def complete(self, system, messages):
            self.calls += 1
            return {'text': json.dumps({'answer': 'These results use the published timetable.',
                                       'cited_fields': ['comparison.counts'], 'uncertain': []})}

    ai = FakeAI()
    app = make_app(tmp_path / 'timetable.sqlite', tmp_path / 'outings', store_path=integrated[1], ai=ai)
    client = Client(app)
    client.login('planner')
    screen = client.request('GET', '/planner/options')
    form = {'csrf': hidden(screen['text'], 'csrf'), 'baseline_id': integrated[2]['baseline_id'],
            'trip_id': 'T2', 'max_shift': '5', 'action': 'search'}
    assert client.request('POST', '/planner/options', form)['status'] == 200
    assert ai.calls == 0
    assert client.request('POST', '/planner/options', {**form, 'action': 'explain', 'csrf': 'wrong'})['status'] == 403
    assert ai.calls == 0
    response = client.request('POST', '/planner/options', {**form, 'action': 'explain'})
    assert response['status'] == 200 and 'AI explanation' in response['text']
    assert ai.calls == 1


def test_reference_view_remains_available_when_group_data_is_absent(demo):
    client = Client(demo[0])
    client.login('planner')
    response = client.request('GET', '/planner?source=sample')
    assert response['status'] == 200
    assert 'Grouped example checks have not been prepared' in response['text']
    assert 'demo-case' in response['text']
    resident = Client(demo[0])
    resident.login('resident-a')
    assert resident.request('GET', '/planner')['status'] == 403


@pytest.mark.parametrize('kind', ['baseline', 'scenario', 'groups'])
def test_readable_downloads_preserve_evidence_and_suppression(integrated, kind):
    app, store, snapshot = integrated
    planner = Client(app)
    planner.login('planner')
    if kind == 'scenario':
        screen = planner.request('GET', '/planner/scenarios')
        response = planner.request('POST', '/planner/scenarios', {
            'csrf': hidden(screen['text'], 'csrf'), 'baseline_id': snapshot['baseline_id'],
            'scenario': 's1-remove-ks-1135', 'action': 'export'})
    else:
        response = planner.request('GET', '/planner/export' if kind == 'baseline'
                                   else '/planner/groups?source=sample&by=area&export=1')
    assert response['status'] == 200
    assert 'attachment' in dict(response['headers'])['Content-Disposition']
    assert '\n  "' in response['text']  # Files are readable without an editor formatter.
    evidence = json.loads(response['text'])
    assert evidence['feed'] == snapshot['feed']
    if kind == 'baseline':
        assert evidence == snapshot
    elif kind == 'scenario':
        assert evidence['baseline_id'] == snapshot['baseline_id']
        assert evidence['comparison']['counts']['worsened'] == 1
        assert evidence['comparison']['outings'][0]['before'] == snapshot['rows'][0]['result']
    else:
        assert evidence['groups']['shown_checks'] == 5
        assert evidence['groups']['hidden_groups'] == 1
        assert '松井田' not in response['text']
        assert 'fake-' not in response['text']
    assert read_baseline(store) == snapshot
