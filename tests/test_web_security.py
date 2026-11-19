"""Regression checks for ambiguous payloads and stale confirmation/source boundaries."""

import io
import json
import sqlite3

import pytest
from wsgiref.util import setup_testing_defaults

from test_midpoint_web import Client, FORM, OUTING, demo, hidden


def raw_api(client, raw: bytes, csrf: str):
    env = {}
    setup_testing_defaults(env)
    env.update(REQUEST_METHOD="POST", PATH_INFO="/api/check", CONTENT_TYPE="application/json",
               CONTENT_LENGTH=str(len(raw)), HTTP_X_CSRF_TOKEN=csrf,
               HTTP_COOKIE="; ".join(f"{key}={value}" for key, value in client.cookies.items()))
    env["wsgi.input"] = io.BytesIO(raw)
    result = {}

    def start(status, headers):
        result["status"] = int(status[:3])

    result["body"] = b"".join(client.app(env, start)).decode("utf-8")
    return result


@pytest.mark.parametrize("kind", ["top-level", "nested"])
def test_duplicate_json_condition_keys_are_rejected(demo, kind):
    client = Client(demo[0])
    client.login("resident-a")
    csrf = hidden(client.request("GET", "/resident")["text"], "csrf")
    body = json.dumps(OUTING)
    if kind == "top-level":
        body = '{"return_deadline":"07:45",' + body[1:]
    else:
        body = body.replace('"activity_min": 60', '"activity_min": 1, "activity_min": 60')
    assert raw_api(client, body.encode("utf-8"), csrf)["status"] == 400


@pytest.mark.parametrize("raw", [
    json.dumps({**OUTING, "origin": "\ud800"}).encode("ascii"),
    json.dumps({**OUTING, "metadata": {"note": "\udfff"}}).encode("ascii"),
    b'{"origin":"\xff"}',
    b"[" * 1100 + b"0" + b"]" * 1100,
])
def test_invalid_unicode_and_excessively_nested_json_are_client_errors(demo, raw):
    client = Client(demo[0])
    client.login("resident-a")
    csrf = hidden(client.request("GET", "/resident")["text"], "csrf")
    assert raw_api(client, raw, csrf)["status"] == 400


@pytest.mark.parametrize("field,value", [("appointment_time", "10:00"), ("budget", "500"), ("max_transfers", "1")])
def test_resident_form_does_not_discard_unsupported_conditions(demo, field, value):
    client = Client(demo[0])
    client.login("resident-a")
    csrf = hidden(client.request("GET", "/resident")["text"], "csrf")
    result = client.request("POST", "/resident", {**FORM, "csrf": csrf, "action": "review", field: value})
    assert result["status"] == 400


def test_out_of_range_saved_record_id_returns_not_found(demo):
    client = Client(demo[0])
    client.login("resident-a")
    assert client.request("GET", "/api/saved/999999999999999999999999999999")["status"] == 404


def test_changed_feed_hash_requires_new_review_and_new_baseline(demo):
    app, store, snapshot = demo
    client = Client(app)
    client.login("resident-a")
    csrf = hidden(client.request("GET", "/resident")["text"], "csrf")
    review = client.request("POST", "/resident", {**FORM, "csrf": csrf, "action": "review"})
    confirmation = hidden(review["text"], "confirmation")
    with sqlite3.connect(store.parent / "timetable.sqlite") as conn:
        conn.execute("UPDATE feeds SET sha256 = ? WHERE feed_id = ?", ("b" * 64, snapshot["feed"]["feed_id"]))
    assert client.request("POST", "/resident", {**FORM, "csrf": csrf, "action": "calculate",
                                                "confirmation": confirmation})["status"] == 400
    planner = Client(app)
    planner.login("planner")
    assert planner.request("GET", "/planner")["status"] == 503
    assert planner.request("GET", "/api/baseline")["status"] == 503
