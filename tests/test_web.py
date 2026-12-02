"""Real-feed regressions through the authenticated, confirmed midpoint workflow.

The page is a WSGI app (Python standard library), so the tests call it directly without starting a server.
These tests use the real An-bus data and the outing files in outings/.
"""

import html
import io
import re
from contextlib import closing
from datetime import date
from http.cookies import SimpleCookie
from pathlib import Path
from urllib.parse import urlencode
from wsgiref.util import setup_testing_defaults

import pytest

from lwd.web.app import make_app
from lwd.data import access
from lwd.data.baseline import feed_metadata, write_baseline
from lwd.data.outings import list_outings
from lwd.data.timetable import open_database, feed_ids, load_day
from lwd.engine.journey import check_outing

ROOT = Path(__file__).resolve().parent.parent
REAL_DB = ROOT / "data" / "lwd.sqlite"
pytestmark = pytest.mark.skipif(not REAL_DB.exists(), reason="run scripts/fetch_gtfs.py first")


def request(client, method, path, form=None):
    body = urlencode(form or {}).encode()
    environ = {}
    setup_testing_defaults(environ)
    environ.update(
        REQUEST_METHOD=method,
        PATH_INFO=path,
        CONTENT_TYPE="application/x-www-form-urlencoded",
        CONTENT_LENGTH=str(len(body)),
    )
    environ["wsgi.input"] = io.BytesIO(body)
    environ["HTTP_COOKIE"] = "; ".join(f"{k}={v}" for k, v in client[1].items())
    status = {}

    def start_response(s, headers):
        status["code"] = s
        for key, value in headers:
            if key.lower() == "set-cookie":
                for name, morsel in SimpleCookie(value).items():
                    client[1][name] = morsel.value

    out = b"".join(client[0](environ, start_response)).decode("utf-8")
    return status["code"], out


def hidden(page, name):
    return html.unescape(re.search(rf"name='{name}' value='([^']*)'", page).group(1))


def call(client, method, path, form=None):
    _, login = request(client, "GET", "/login")
    code, _ = request(client, "POST", "/login", {
        "username": "planner" if path == "/planner" else "resident-a",
        "password": "fictional-test-password", "csrf": hidden(login, "csrf"),
    })
    assert code.startswith("303")
    if method != "POST":
        return request(client, method, path, form)
    _, resident = request(client, "GET", "/resident")
    values = {**form, "csrf": hidden(resident, "csrf"), "action": "review"}
    code, review = request(client, "POST", path, values)
    assert code.startswith("200") and "Confirm your outing" in review
    return request(client, "POST", path, {**values, "action": "calculate",
                                          "confirmation": hidden(review, "confirmation")})


def prepared_app(tmp_path, romaji=False):
    store = tmp_path / "app.sqlite"
    access.init_store(store)
    for username, role in (("resident-a", "resident"), ("planner", "planner")):
        access.create_user(store, username, "fictional-test-password", role)
    with closing(open_database(REAL_DB)) as conn:
        feed = feed_ids(conn)[0]
        rows = [{"outing": outing, "result": check_outing(outing, load_day(conn, feed, date.fromisoformat(outing["date"])))}
                for outing in list_outings(ROOT / "outings")]
        write_baseline(store, feed_metadata(conn, feed), rows)
    return make_app(REAL_DB, ROOT / "outings", romaji=romaji, store_path=store), {}


@pytest.fixture
def app(tmp_path):
    return prepared_app(tmp_path)


@pytest.fixture
def app_romaji(tmp_path):
    return prepared_app(tmp_path, romaji=True)


HC_001_FORM = {
    "origin": "みのりが丘３番街",
    "destination": "ベイシアモール入口",
    "date": "2026-11-17",
    "activity_min": "60",
    "earliest_departure": "09:00",
    "return_deadline": "13:00",
}


# 1
def test_resident_form_gives_the_same_result_as_the_command(app):
    code, page = call(app, "POST", "/resident", HC_001_FORM)
    assert code.startswith("200")
    assert "works_by_timetable" in page
    for t in ("09:18", "09:47", "12:07", "12:28"):
        assert t in page


# 2
def test_unknown_stop_shows_unable_to_determine_not_an_error(app):
    code, page = call(app, "POST", "/resident", {**HC_001_FORM, "origin": "Nowhere"})
    assert code.startswith("200")
    assert "unable_to_determine" in page


# 3
def test_planner_table_lists_every_outing_with_its_result(app):
    code, page = call(app, "GET", "/planner")
    assert code.startswith("200")
    # The outing rows contain nested journey tables. Capture each whole outer
    # row so collapsed calculation details remain part of the correct outing.
    from html.parser import HTMLParser

    class OutingRows(HTMLParser):
        def __init__(self):
            super().__init__(convert_charrefs=False)
            self.depth, self.parts, self.rows = 0, [], []

        def handle_starttag(self, tag, attrs):
            if tag == 'tr':
                self.depth += 1
            if self.depth:
                self.parts.append(self.get_starttag_text())

        def handle_endtag(self, tag):
            if self.depth:
                self.parts.append(f'</{tag}>')
            if tag == 'tr':
                self.depth -= 1
                if self.depth == 0:
                    self.rows.append(''.join(self.parts))
                    self.parts = []

        def handle_data(self, data):
            if self.depth:
                self.parts.append(data)

    parser = OutingRows()
    parser.feed(page)
    rows = parser.rows

    def row_for(outing_id):
        found = [r for r in rows if f">{outing_id}<" in r]
        assert len(found) == 1, outing_id
        return found[0]

    assert "works_by_timetable" in row_for("hc-001")
    assert "no_suitable_journey" in row_for("hc-002")
    assert "return_after_last_departure" in row_for("hc-002")


# 4 With the switch on (class demo), stop names get their romanized official reading.
def test_stop_names_are_shown_with_their_romanized_reading(app_romaji):
    code, page = call(app_romaji, "POST", "/resident", HC_001_FORM)
    assert "Minorigaoka 3 bangai (みのりが丘３番街)" in page
    assert "Beishiamōruiriguchi (ベイシアモール入口)" in page


# 5 With the switch off (the default, and the ODPT version), stop names are Japanese only.
def test_stop_names_are_japanese_only_by_default(app):
    for method, path, form in (("POST", "/resident", HC_001_FORM), ("GET", "/planner", None)):
        code, page = call(app, method, path, form)
        assert "みのりが丘３番街" in page
        assert "Minorigaoka" not in page
        assert "romanized" not in page


# 6 The walking choice reaches the engine: hc-001 with 5 minutes each way (hand-checked on Nov 18).
def test_walking_choice_from_the_form(app):
    code, page = call(app, "POST", "/resident", {**HC_001_FORM, "walk_home_min": "5", "walk_dest_min": "5"})
    assert "works_by_timetable" in page
    for t in ("09:13", "09:18", "09:47", "09:52", "10:52", "12:07", "12:28", "12:33"):
        assert t in page


# 7 The two walking choices are separate: 10 min at home, 0 at the mall.
def test_home_and_destination_walking_are_separate(app):
    code, page = call(app, "POST", "/resident", {**HC_001_FORM, "walk_home_min": "10", "walk_dest_min": "0"})
    assert "works_by_timetable" in page
    for t in ("09:08", "09:18", "09:47", "10:47", "12:07", "12:28", "12:38"):
        assert t in page
