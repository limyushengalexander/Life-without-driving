"""Explicit resident sharing reaches only suppressed, source-separated planner groups."""
import json

from test_midpoint_web import Client, FORM, demo, hidden
from test_integrated_workspaces import integrated
from test_next_day import calculate, form_with_button, saved_record
from lwd.data.baseline import read_baseline


def planner_client(app):
    client = Client(app)
    assert client.login('planner')['status'] == 303
    return client


def groups(client, source='reports', by='purpose'):
    response = client.request('GET', f'/planner/groups?source={source}&by={by}&export=1')
    assert response['status'] == 200
    return json.loads(response['text'])


def test_purpose_survives_review_next_day_and_private_save_without_sharing(demo):
    app, store, baseline = demo
    r = Client(app)
    r.login('resident-a')
    screen = r.request('GET', '/resident')['text']
    assert "select name='purpose'" in screen
    assert 'Hospital visit' in screen and 'Prefer not to say' in screen
    form, checked = calculate(r, purpose='hospital')
    assert 'Hospital visit' in checked['text']
    assert 'Share with planner' in checked['text']
    assert 'Other / unassigned' in checked['text']
    saved = saved_record(r, r.request('POST', '/resident', {**form, 'action': 'save'}))
    assert saved['outing']['purpose'] == 'hospital'
    next_form = form_with_button(checked['text'], 'Check next day')
    assert next_form['purpose'] == 'hospital'
    assert r.request('POST', '/resident', next_form)['status'] == 200
    evidence = groups(planner_client(app))
    assert evidence['source'] == 'resident_reports'
    assert evidence['groups']['groups'] == []
    assert evidence['groups']['hidden_groups'] == 0
    assert read_baseline(store) == baseline


def test_explicit_sharing_is_idempotent_and_suppressed_until_five_checks(integrated):
    app, store, baseline = integrated
    r, p = Client(app), planner_client(app)
    r.login('resident-a')
    sample_before = groups(p, 'sample', 'area')
    for i in range(5):
        _, checked = calculate(r, purpose='shopping', earliest_departure=f'07:{30+i:02d}')
        share = form_with_button(checked['text'], 'Share with planner')
        shared = r.request('POST', '/resident', share)
        assert shared['status'] == 200 and 'Shared with the planner' in shared['text']
        retry = r.request('POST', '/resident', share)
        assert retry['status'] == 200 and 'already shared' in retry['text']
        data = groups(p)
        if i < 4:
            assert data['groups']['shown_checks'] == 0
            assert data['groups']['hidden_groups'] == 1
            assert data['groups']['groups'] == []
        else:
            assert data['groups']['shown_checks'] == 5
            assert data['groups']['groups'][0]['purpose'] == 'shopping'
            assert data['groups']['groups'][0]['works_by_timetable'] == 5
    assert groups(p, 'sample', 'area') == sample_before
    assert read_baseline(store) == baseline
    encoded = json.dumps(groups(p))
    for private in ('resident-a', 'user_id', 'check_id', 'Station', 'Hospital', '2026-11-20', '07:30'):
        assert private not in encoded
    assert 'You have no saved outings yet.' in r.request('GET', '/resident/saved')['text']
    screen = p.request('GET', '/planner')['text']
    assert "value='reports' selected" in screen
    assert p.request('GET', '/planner/groups?source=private')['status'] == 400


def test_share_requires_resident_csrf_and_exact_confirmed_purpose(demo):
    app, _, _ = demo
    r = Client(app)
    r.login('resident-a')
    form, checked = calculate(r, purpose='hospital')
    share = form_with_button(checked['text'], 'Share with planner')
    assert r.request('POST', '/resident', {**share, 'csrf': 'wrong'})['status'] == 403
    assert r.request('POST', '/resident', {**share, 'confirmation': 'wrong'})['status'] == 400
    assert r.request('POST', '/resident', {**share, 'purpose': 'shopping'})['status'] == 400
    assert r.request('POST', '/resident', {**form, 'action': 'review', 'purpose': '<script>'})['status'] == 400
    other = Client(app)
    other.login('resident-b')
    other_csrf = hidden(other.request('GET', '/resident')['text'], 'csrf')
    assert other.request('POST', '/resident', {**share, 'csrf': other_csrf})['status'] == 400
    p = planner_client(app)
    assert p.request('POST', '/resident', share)['status'] == 403
    assert r.request('GET', '/planner/groups?source=reports&export=1')['status'] == 403
    assert groups(p)['groups']['hidden_groups'] == 0


def test_planner_ai_receives_only_suppressed_report_groups(demo, tmp_path):
    from lwd.web.app import make_app

    class SpyAI:
        calls = []
        def complete(self, system, messages):
            self.calls.append(messages)
            raise RuntimeError('simulated offline explanation')

    ai = SpyAI()
    _, store, baseline = demo
    app = make_app(tmp_path / 'timetable.sqlite', tmp_path / 'outings', store_path=store, ai=ai)
    r, p = Client(app), planner_client(app)
    r.login('resident-a')
    _, result = calculate(r, purpose='leisure', date='2026-11-21')
    assert r.request('POST', '/resident', form_with_button(result['text'], 'Share with planner'))['status'] == 200
    assert ai.calls == []
    page = p.request('GET', '/planner')['text']
    response = p.request('POST', '/planner/explain', {'csrf': hidden(page, 'csrf'),
        'baseline_id': baseline['baseline_id'], 'groups': 'purpose', 'group_source': 'reports', 'lang': 'en'})
    assert response['status'] == 200 and 'Fixed explanation' in response['text']
    assert len(ai.calls) == 1
    sent = json.dumps(ai.calls)
    assert 'resident_reports' in sent
    assert 'leisure' not in sent and '2026-11-21' not in sent and 'resident-a' not in sent
