"""Display readings must not replace stored names, mix feed versions or weaken ownership."""
from copy import deepcopy
import json
import pytest

from lwd.data import access
from lwd.web.app import make_app
from test_midpoint_web import Client, demo


@pytest.mark.parametrize('romaji', [True, False])
def test_saved_list_uses_each_records_feed_without_changing_private_evidence(demo, tmp_path, monkeypatch, romaji):
    _, store, snapshot = demo
    owner = access.authenticate(store, 'resident-a', 'fictional-test-password')['user_id']
    outing = deepcopy(snapshot['rows'][0]['outing'])
    originals = []
    for feed in ('older-feed', snapshot['feed']['feed_id']):
        result = deepcopy(snapshot['rows'][0]['result'])
        result['data'] = {**result.get('data', {}), 'feed_id': feed}
        identifier = access.save_outing(store, owner, outing, result)
        originals.append((identifier, deepcopy(outing), deepcopy(result)))

    reads = []

    def readings(conn, feed):
        reads.append(feed)
        return {'Station': 'ふるえき' if feed == 'older-feed' else 'えき', 'Hospital': 'びょういん'}

    monkeypatch.setattr('lwd.web.app.stop_readings', readings)
    monkeypatch.setattr('lwd.web.app.feed_ids', lambda conn: ['older-feed', snapshot['feed']['feed_id']])
    app = make_app(tmp_path / 'timetable.sqlite', tmp_path / 'outings', romaji=romaji, store_path=store)
    resident = Client(app)
    resident.login('resident-a')
    page = resident.request('GET', '/resident/saved')
    assert page['status'] == 200
    if romaji:
        assert 'Furueki (Station)' in page['text'] and 'Eki (Station)' in page['text']
        assert 'Byōin (Hospital)' in page['text']
        assert sorted(reads) == sorted(['older-feed', snapshot['feed']['feed_id']])
    else:
        assert 'Station → Hospital' in page['text']
        assert 'Eki (Station)' not in page['text'] and reads == []
    for identifier, original_outing, original_result in originals:
        evidence = json.loads(resident.request('GET', f'/api/saved/{identifier}')['text'])
        assert evidence['outing'] == original_outing
        assert evidence['result'] == original_result

    other = Client(app)
    other.login('resident-b')
    assert 'Station' not in other.request('GET', '/resident/saved')['text']
    for identifier, _, _ in originals:
        assert other.request('GET', f'/api/saved/{identifier}')['status'] == 404
