"""The street/route map keeps public assets separate from protected planner data."""

import pytest

from test_midpoint_web import Client, demo, hidden


def test_planner_uses_one_geographic_view_with_local_assets_and_limited_network_access(demo):
    client = Client(demo[0])
    client.login('planner')
    response = client.request('GET', '/planner')
    assert response['status'] == 200
    assert response['text'].count('data-public-map=') == 1
    assert '<iframe' not in response['text']
    assert '/assets/leaflet.js' in response['text'] and '/assets/map.js' in response['text']
    assert 'map-fallback' in response['text'] and '<svg' in response['text']
    headers = dict(response['headers'])
    csp = headers['Content-Security-Policy']
    assert "script-src 'self'" in csp
    assert "img-src 'self' https://tile.openstreetmap.org" in csp
    assert 'unsafe-eval' not in csp and 'frame-src' not in csp
    assert headers['Referrer-Policy'] == 'strict-origin-when-cross-origin'
    explanation = client.request('POST', '/planner/explain', {
        'csrf': hidden(response['text'], 'csrf'), 'baseline_id': demo[2]['baseline_id'],
        'question': 'Explain these results', 'lang': 'en'})
    assert explanation['status'] == 200 and 'data-public-map=' in explanation['text']
    assert dict(explanation['headers'])['Content-Security-Policy'] == csp
    resident = Client(demo[0])
    resident.login('resident-a')
    assert resident.request('GET', '/planner')['status'] == 403
    resident_headers = dict(resident.request('GET', '/resident')['headers'])
    assert 'script-src' not in resident_headers['Content-Security-Policy']
    assert resident_headers['Referrer-Policy'] == 'no-referrer'


@pytest.mark.parametrize('path,kind', [('/assets/leaflet.js', 'javascript'),
                                      ('/assets/map.js', 'javascript'),
                                      ('/assets/leaflet.css', 'text/css')])
def test_known_static_assets_are_public_without_sessions_or_mutation(demo, path, kind):
    client = Client(demo[0])
    response = client.request('GET', path)
    assert response['status'] == 200
    headers = dict(response['headers'])
    assert kind in headers['Content-Type']
    assert headers['X-Content-Type-Options'] == 'nosniff'
    assert not client.cookies
    assert client.request('POST', path)['status'] == 405


@pytest.mark.parametrize('path', ['/assets/../secrets/demo-accounts.txt', '/assets/.env',
                                  '/assets/%2e%2e/data/app.sqlite', '/assets/map.js/extra',
                                  '/assets/unknown.js'])
def test_asset_routes_cannot_read_arbitrary_files(demo, path):
    response = Client(demo[0]).request('GET', path)
    assert response['status'] == 404
    assert 'fictional-test-password' not in response['text']
