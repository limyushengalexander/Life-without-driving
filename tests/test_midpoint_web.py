"""Midpoint contracts: server permissions, confirmation, private cases and baseline map."""
import html
import io
import json
import re
import sqlite3
import zipfile
from datetime import date
from http.cookies import SimpleCookie
from pathlib import Path
from urllib.parse import urlencode
from wsgiref.util import setup_testing_defaults

import pytest

from lwd.data import access
from lwd.data.baseline import feed_metadata, read_baseline, write_baseline
from lwd.data.gtfs_import import import_feed
from lwd.data.timetable import load_day
from lwd.engine.journey import check_outing
from lwd.web.app import make_app, result_card


class Client:
    def __init__(self, app):
        self.app, self.cookies = app, {}

    def request(self, method, path, form=None, payload=None, headers=None):
        body = json.dumps(payload).encode() if payload is not None else urlencode(form or {}).encode()
        env = {}
        setup_testing_defaults(env)
        route, _, query = path.partition('?')
        env.update(REQUEST_METHOD=method, PATH_INFO=route, QUERY_STRING=query,
                   CONTENT_LENGTH=str(len(body)), CONTENT_TYPE='application/json' if payload is not None
                   else 'application/x-www-form-urlencoded', **{'wsgi.input': io.BytesIO(body)})
        env['HTTP_COOKIE'] = '; '.join(f'{k}={v}' for k, v in self.cookies.items())
        env.update(headers or {})
        response = {}

        def start(status, pairs):
            response['status'], response['headers'] = int(status[:3]), pairs
            for key, value in pairs:
                if key.lower() == 'set-cookie':
                    cookie = SimpleCookie(value)
                    for name, morsel in cookie.items():
                        if morsel['max-age'] == '0':
                            self.cookies.pop(name, None)
                        else:
                            self.cookies[name] = morsel.value

        response['text'] = b''.join(self.app(env, start)).decode()
        return response

    def login(self, username):
        page = self.request('GET', '/login')['text']
        return self.request('POST', '/login', {'username': username, 'password': 'fictional-test-password',
                                             'csrf': hidden(page, 'csrf')})


def hidden(page, name):
    return html.unescape(re.search(rf"name='{name}' value='([^']*)'", page).group(1))


FORM = dict(origin='Station', destination='Hospital', date='2026-11-20', activity_min='60',
            earliest_departure='07:30', return_deadline='13:00', walk_home_min='0', walk_dest_min='0')
OUTING = {'outing_id': 'demo-case', 'origin': 'Station', 'date': '2026-11-20',
          'destinations': [{'stop': 'Hospital', 'activity_min': 60}], 'earliest_departure': '07:30',
          'return_deadline': '13:00', 'walk_home_min': 0, 'walk_dest_min': 0, 'max_transfers': 0}


@pytest.fixture
def demo(tmp_path):
    fixture = Path(__file__).parent / 'fixtures' / 'mini_gtfs'
    zip_path = tmp_path / 'feed.zip'
    with zipfile.ZipFile(zip_path, 'w') as z:
        for f in fixture.iterdir():
            z.write(f, f.name)
    db, store = tmp_path / 'timetable.sqlite', tmp_path / 'app.sqlite'
    feed_id = import_feed(zip_path, db, source_url='https://example.org/fixture.zip', licence='test',
                          retrieved_at='2026-11-19T09:00:00Z')
    access.init_store(store)
    for name, role in [('resident-a', 'resident'), ('resident-b', 'resident'), ('planner', 'planner')]:
        access.create_user(store, name, 'fictional-test-password', role)
    with sqlite3.connect(db) as conn:
        meta = feed_metadata(conn, feed_id)
        result = check_outing(OUTING, load_day(conn, feed_id, date(2026, 11, 20)))
    snapshot = write_baseline(store, meta, [{'outing': OUTING, 'result': result}])
    return make_app(db, tmp_path, store_path=store), store, snapshot


def test_login_required_and_role_restrictions_are_server_enforced(demo):
    app, _, _ = demo
    client = Client(app)
    assert client.request('GET', '/resident')['status'] == 303
    assert client.request('GET', '/api/baseline')['status'] == 401
    assert client.login('resident-a')['status'] == 303
    assert client.request('GET', '/planner')['status'] == 403
    assert client.request('GET', '/api/baseline')['status'] == 403
    planner = Client(app)
    assert planner.login('planner')['status'] == 303
    assert planner.request('GET', '/resident')['status'] == 403
    assert planner.request('POST', '/api/check', payload=OUTING)['status'] == 403


def test_login_csrf_cookie_flags_and_logout(demo):
    app, _, _ = demo
    c = Client(app)
    assert c.request('POST', '/login', {'username': 'planner', 'password': 'fictional-test-password'})['status'] == 403
    response = c.login('planner')
    cookie = next(v for k, v in response['headers'] if k == 'Set-Cookie' and 'lwd_session=' in v)
    assert 'HttpOnly' in cookie and 'SameSite=Strict' in cookie
    page = c.request('GET', '/planner')['text']
    assert c.request('POST', '/logout', {'csrf': hidden(page, 'csrf')})['status'] == 303
    assert c.request('GET', '/api/baseline')['status'] == 401


def test_confirmation_then_calculation_and_private_save(demo):
    app, store, initial = demo
    a = Client(app)
    a.login('resident-a')
    csrf = hidden(a.request('GET', '/resident')['text'], 'csrf')
    form = {**FORM, 'csrf': csrf, 'action': 'review'}
    review = a.request('POST', '/resident', form)
    assert review['status'] == 200 and 'Confirm your outing' in review['text']
    assert "class='card works_by_timetable'" not in review['text']
    assert 'Calculated from the timetable' not in review['text']
    form.update(action='calculate', confirmation=hidden(review['text'], 'confirmation'))
    result = a.request('POST', '/resident', form)
    assert 'works_by_timetable' in result['text'] and '12:15' in result['text']
    assert '2026-11-19T09:00:00Z' in result['text']
    assert '2026-11-30' in result['text']
    saved = a.request('POST', '/resident', {**form, 'action': 'save'})
    assert saved['status'] == 303
    saved_url = dict(saved['headers'])['Location']
    assert 'Hospital' in a.request('GET', saved_url)['text']
    b = Client(app)
    b.login('resident-b')
    assert b.request('GET', saved_url)['status'] == 404
    identifier = saved_url.rsplit('/', 1)[1]
    assert b.request('GET', '/api/saved/' + identifier)['status'] == 404
    assert 'Hospital' not in b.request('GET', '/resident/saved')['text']
    assert read_baseline(store)['baseline_id'] == initial['baseline_id']


def test_confirmation_tamper_csrf_and_bad_input(demo):
    app, _, _ = demo
    c = Client(app)
    c.login('resident-a')
    csrf = hidden(c.request('GET', '/resident')['text'], 'csrf')
    assert c.request('POST', '/resident', FORM)['status'] == 403
    assert c.request('POST', '/resident', {**FORM, 'csrf': csrf, 'activity_min': '-1'})['status'] == 400
    review = c.request('POST', '/resident', {**FORM, 'csrf': csrf, 'action': 'review'})
    token = hidden(review['text'], 'confirmation')
    assert c.request('POST', '/resident', {**FORM, 'csrf': csrf, 'action': 'calculate',
                                          'confirmation': token, 'return_deadline': '12:00'})['status'] == 400
    assert c.request('POST', '/api/check', payload=OUTING)['status'] == 403
    checked = c.request('POST', '/api/check', payload=OUTING, headers={'HTTP_X_CSRF_TOKEN': csrf})
    assert checked['status'] == 200 and json.loads(checked['text'])['status'] == 'works_by_timetable'


def test_resident_extended_inputs_survive_review_save_and_cannot_be_tampered(demo):
    c = Client(demo[0])
    c.login('resident-a')
    screen = c.request('GET', '/resident')['text']
    for field in ('max_transfers', 'appointment', 'budget_yen'):
        assert f"name='{field}'" in screen
    form = {**FORM, 'csrf': hidden(screen, 'csrf'), 'action': 'review',
            'max_transfers': '1', 'appointment': '09:30', 'budget_yen': '500'}
    review = c.request('POST', '/resident', form)
    assert review['status'] == 200
    for field in ('max_transfers', 'appointment', 'budget_yen'):
        assert hidden(review['text'], field) == form[field]
    form.update(action='calculate', confirmation=hidden(review['text'], 'confirmation'))
    for field, changed in [('max_transfers', '0'), ('appointment', '09:31'), ('budget_yen', '501')]:
        assert c.request('POST', '/resident', {**form, field: changed})['status'] == 400
    calculated = c.request('POST', '/resident', form)
    assert calculated['status'] == 200
    assert '09:30' in calculated['text'] and 'Adult cash fare' in calculated['text']
    saved = c.request('POST', '/resident', {**form, 'action': 'save'})
    assert saved['status'] == 303
    record_id = dict(saved['headers'])['Location'].rsplit('/', 1)[1]
    record = json.loads(c.request('GET', '/api/saved/' + record_id)['text'])
    assert record['outing']['max_transfers'] == 1
    assert record['outing']['destinations'][0]['appointment'] == '09:30'
    assert record['outing']['budget_yen'] == 500


@pytest.mark.parametrize('extra', [{'appointment': '25:00'}, {'budget_yen': '-1'}, {'max_transfers': 'many'}])
def test_resident_extended_inputs_are_validated(demo, extra):
    c = Client(demo[0])
    c.login('resident-a')
    csrf = hidden(c.request('GET', '/resident')['text'], 'csrf')
    response = c.request('POST', '/resident', {**FORM, 'csrf': csrf, 'action': 'review', **extra})
    assert response['status'] == 400
    assert 'Unsupported form fields' not in response['text']


def test_result_card_shows_engine_transfer_fare_and_unknowns_without_html_injection():
    result = {'status': 'works_by_timetable', 'reason': 'Published journey', 'reason_code': 'ok',
              'outward': {'depart': '08:00', 'arrive': '09:00',
                          'legs': [{'board': '<script>x</script>', 'alight': 'Hospital',
                                    'depart': '08:00', 'arrive': '09:00', 'route_id': 'A'}],
                          'transfers': [{'stop': 'Hub', 'wait_min': 12, 'min_transfer_min': 3, 'walk_m': 80}],
                          'backup': {'depart': '08:50', 'arrive': '09:30', 'in_time': False}},
              'fare': {'total_yen': 600, 'outward_yen': 300, 'return_yen': 300,
                       'basis': 'Adult cash fare', 'unknown_routes': [], 'notes': ['Fictional fare note'],
                       'day_pass': {'name': 'Day pass', 'price_yen': 500, 'cheaper': True, 'source': 'https://example.org/fares'}},
              'notes': ['No delay data.']}
    card = result_card(result, {})
    for text in ('Hub', '12 min', '3 min', '80 m', '08:50', '09:30', 'too late', '¥600', '¥500', 'https://example.org/fares', 'No delay data.'):
        assert text in card
    assert '<script>' not in card and '&lt;script&gt;' in card
    result['fare']['total_yen'] = None
    result['fare']['unknown_routes'] = ['A']
    card = result_card(result, {})
    assert 'Total: Unknown' in card and 'Unknown routes: A' in card


def test_planner_baseline_map_is_versioned_and_not_resident_history(demo):
    app, store, snapshot = demo
    c = Client(app)
    c.login('planner')
    page = c.request('GET', '/planner')
    assert page['status'] == 200
    assert '<svg' in page['text'] and 'Routes and stops' in page['text']
    assert 'data-origin=' not in page['text']
    assert 'demo-case' in page['text'] and snapshot['baseline_id'][:12] in page['text']
    data = json.loads(c.request('GET', '/api/baseline')['text'])
    assert data['baseline_id'] == snapshot['baseline_id']
    assert read_baseline(store) == snapshot


def test_forged_session_cookie_grants_no_access(demo):
    c = Client(demo[0])
    c.cookies['lwd_session'] = 'planner'
    assert c.request('GET', '/api/baseline')['status'] == 401
