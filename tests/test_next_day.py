"""The explicit dated next-day control reuses confirmed resident calculations."""
import html
import json
import re

import pytest

from test_midpoint_web import Client, FORM, demo, hidden
from lwd.data.baseline import read_baseline
from lwd.web.app import make_app


def form_with_button(page, prefix):
    for form in re.findall(r"<form\b.*?</form>", page, re.S):
        button = re.search(r"<button\b[^>]*>(.*?)</button>", form, re.S)
        if button and html.unescape(button.group(1)).startswith(prefix):
            return {html.unescape(name): html.unescape(value)
                    for name, value in re.findall(r"name='([^']+)' value='([^']*)'", form)}
    raise AssertionError(f"No form has button {prefix!r}")


def calculate(client, **conditions):
    csrf = hidden(client.request("GET", "/resident")["text"], "csrf")
    form = {**FORM, **conditions, "csrf": csrf, "action": "review"}
    review = client.request("POST", "/resident", form)
    assert review["status"] == 200
    form.update(action="calculate", confirmation=hidden(review["text"], "confirmation"))
    result = client.request("POST", "/resident", form)
    assert result["status"] == 200
    return form, result


def saved_record(client, response):
    assert response["status"] == 303
    record_id = dict(response["headers"])["Location"].rsplit("/", 1)[1]
    return json.loads(client.request("GET", "/api/saved/" + record_id)["text"])


def test_next_day_preserves_conditions_and_private_evidence_without_ai(demo, tmp_path):
    class SpyAI:
        calls = 0

        def complete(self, system, messages):
            self.calls += 1
            return {"text": '{"answer":"Unexpected call","cited_fields":[],"uncertain":[]}'}

    ai = SpyAI()
    _, store, baseline = demo
    app = make_app(tmp_path / "timetable.sqlite", tmp_path / "outings", store_path=store, ai=ai)
    client = Client(app)
    client.login("resident-a")
    original_form, result = calculate(
        client, max_transfers="1", appointment="09:30", budget_yen="0",
        walk_home_min="17", walk_dest_min="23",
    )
    original = saved_record(client, client.request("POST", "/resident", {**original_form, "action": "save"}))
    saved_list_before = client.request("GET", "/resident/saved")["text"]
    next_form = form_with_button(result["text"], "Check next day — 2026-11-21")
    assert "All other outing conditions stay the same." in result["text"]
    assert next_form["action"] == "calculate"
    assert next_form["confirmation"] != original_form["confirmation"]
    for field, value in original_form.items():
        if field not in {"date", "confirmation"}:
            assert next_form[field] == value
    next_result = client.request("POST", "/resident", next_form)
    assert next_result["status"] == 200
    assert "2026-11-21 · Japan local time" in next_result["text"]
    assert client.request("GET", "/resident/saved")["text"] == saved_list_before
    assert read_baseline(store) == baseline
    assert ai.calls == 0

    save_next = form_with_button(next_result["text"], "Save to my outings")
    saved_next = saved_record(client, client.request("POST", "/resident", save_next))
    assert saved_next["outing"] == {**original["outing"], "date": "2026-11-21"}
    assert json.loads(client.request("GET", "/api/saved/" + str(original["id"]))["text"]) == original
    assert read_baseline(store) == baseline
    assert ai.calls == 0


def test_next_day_preserves_missing_optional_fields(demo):
    client = Client(demo[0])
    client.login("resident-a")
    _, result = calculate(client)
    next_form = form_with_button(result["text"], "Check next day")
    assert next_form["appointment"] == next_form["budget_yen"] == ""
    assert next_form["max_transfers"] == "0"
    response = client.request("POST", "/resident", next_form)
    assert response["status"] == 200
    assert "No budget limit; show published fares" in response["text"]
    assert "No fixed appointment; activity starts on arrival" in response["text"]


@pytest.mark.parametrize("start,target", [
    ("2026-11-30", "2026-12-01"),
    ("2026-12-31", "2027-01-01"),
    ("2028-02-28", "2028-02-29"),
    ("2028-02-29", "2028-03-01"),
])
def test_next_day_uses_outing_date_and_handles_calendar_boundaries(demo, start, target):
    client = Client(demo[0])
    client.login("resident-a")
    _, result = calculate(client, date=start)
    next_form = form_with_button(result["text"], "Check next day — " + target)
    assert next_form["date"] == target
    response = client.request("POST", "/resident", next_form)
    assert response["status"] == 200
    assert target + " · Japan local time" in response["text"]
    # The fixture covers November 2026 only; valid later dates stay unknown.
    assert "unable_to_determine" in response["text"]
    assert "date_outside_timetable" in response["text"]


def test_next_day_uses_existing_confirmation_csrf_and_role_checks(demo):
    client = Client(demo[0])
    client.login("resident-a")
    original, result = calculate(client)
    next_form = form_with_button(result["text"], "Check next day")
    assert client.request("POST", "/resident", {**next_form, "confirmation": original["confirmation"]})["status"] == 400
    assert client.request("POST", "/resident", {**next_form, "date": "2026-11-22"})["status"] == 400
    assert client.request("POST", "/resident", {**next_form, "csrf": ""})["status"] == 403
    planner = Client(demo[0])
    planner.login("planner")
    assert planner.request("POST", "/resident", next_form)["status"] == 403
    assert client.request("POST", "/resident", next_form)["status"] == 200


def test_next_day_overflow_keeps_current_result_visible(demo):
    client = Client(demo[0])
    client.login("resident-a")
    _, result = calculate(client, date="9999-12-31")
    assert "9999-12-31 · Japan local time" in result["text"]
    assert "date_outside_timetable" in result["text"]
    assert "A next-day check is unavailable after 9999-12-31." in result["text"]
    assert "Check next day" not in result["text"]
    assert "Save to my outings" in result["text"]
