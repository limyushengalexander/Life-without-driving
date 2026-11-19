"""Minimal local web page: a resident form and a planner table (first version, Nov 18).

A WSGI app using the Python standard library only. It takes form input and shows results. It reads outings and the
database through the data layer and calls the same engine as the command. No login or roles, and no map, yet. With romaji=True (class demo), stop names also get their romanized official
reading; off by default, as in the ODPT version.
"""

from __future__ import annotations

import html
from datetime import date
from pathlib import Path
from urllib.parse import parse_qs

from lwd.data.outings import list_outings
from lwd.data.timetable import feed_ids, load_day, open_database, stop_name_list, stop_readings
from lwd.engine.journey import check_outing
from lwd.text.romaji import label, relabel

STYLE = """
body { font-family: system-ui, sans-serif; max-width: 860px; margin: 24px auto; padding: 0 16px; color: #222; }
nav a { margin-right: 16px; }
.note { background: #fff6d6; border: 1px solid #e6d28a; padding: 8px 12px; font-size: 14px; }
label { display: block; margin-top: 10px; }
.card { border: 1px solid #ccc; border-radius: 6px; padding: 12px 16px; margin-top: 16px; }
.works_by_timetable { border-left: 6px solid #2e7d32; }
.no_suitable_journey { border-left: 6px solid #c62828; }
.unable_to_determine { border-left: 6px solid #757575; }
table { border-collapse: collapse; width: 100%; margin-top: 12px; }
th, td { border: 1px solid #ccc; padding: 6px 8px; text-align: left; vertical-align: top; }
"""

WALK_CHOICES = (0, 5, 10, 15)

NOTE = (
    "Prototype, first version. Results say whether an outing works by the published timetable; they are not a "
    "guarantee. Direct buses only. Walking is the minutes you give, not calculated. Login, roles and the map are not "
    "built yet."
)
ROMAJI_NOTE = (
    " English stop names are romanized from the official kana readings in the data (a reading, not a translation)."
)


def esc(value) -> str:
    return html.escape("" if value is None else str(value))


def page(title: str, body: str, note: str = NOTE) -> bytes:
    return (
        f"<!doctype html><html lang='en'><head><meta charset='utf-8'>"
        f"<meta name='viewport' content='width=device-width, initial-scale=1'>"
        f"<title>{esc(title)}</title><style>{STYLE}</style></head><body>"
        f"<nav><a href='/resident'>Resident: check an outing</a><a href='/planner'>Planner: test outings</a></nav>"
        f"<h1>{esc(title)}</h1><p class='note'>{esc(note)}</p>{body}</body></html>"
    ).encode("utf-8")


def result_card(r: dict, readings: dict[str, str]) -> str:
    def leg(x):
        return f"{esc(x['depart'])} → {esc(x['arrive'])}" if x else "none"

    activity = f"{esc(r['activity']['start'])} – {esc(r['activity']['end'])}" if r["activity"] else "none"
    a = r["assumptions"]
    rows = [
        ("Status", f"<strong>{esc(r['status'])}</strong> ({esc(r['reason_code'])})"),
        ("Reason", esc(relabel(r["reason"], readings))),
        ("Leave home", esc(r["outward"]["leave_home"]) if r["outward"] else "none"),
        ("Outward", leg(r["outward"])),
        ("Activity", activity),
        ("Return", leg(r["return"])),
        ("Home", esc(r["return"]["home"]) if r["return"] else "none"),
        ("Assumptions", f"Walking {esc(a['walk_home_min'])} min at home, {esc(a['walk_dest_min'])} min at the destination "
                        "(each way; given, not calculated), direct buses only"),
        ("Data", esc(r["data_version"])),
    ]
    body = "".join(f"<tr><th>{k}</th><td>{v}</td></tr>" for k, v in rows)
    return f"<div class='card {esc(r['status'])}'><table>{body}</table></div>"


def make_app(db_path: Path | str, outings_dir: Path | str, romaji: bool = False):
    note = NOTE + (ROMAJI_NOTE if romaji else "")

    def readings_for(conn, feed_id):
        return stop_readings(conn, feed_id) if romaji else {}

    def run(conn, feed_id, outing):
        day = load_day(conn, feed_id, date.fromisoformat(outing["date"]))
        return check_outing(outing, day)

    def resident(conn, feed_id, form):
        names = stop_name_list(conn, feed_id)
        readings = readings_for(conn, feed_id)
        f = {k: v[0] for k, v in form.items()}
        values = {
            "origin": f.get("origin", ""),
            "destination": f.get("destination", ""),
            "date": f.get("date", ""),
            "activity_min": f.get("activity_min", "60"),
            "earliest_departure": f.get("earliest_departure", "09:00"),
            "return_deadline": f.get("return_deadline", "13:00"),
            "walk_home_min": f.get("walk_home_min", "0"),
            "walk_dest_min": f.get("walk_dest_min", "0"),
        }

        def select(name):
            opts = "".join(
                f"<option value='{esc(n)}'{' selected' if n == values[name] else ''}>{esc(label(n, readings))}</option>"
                for n in names
            )
            return f"<select name='{name}' required><option value=''>—</option>{opts}</select>"

        def walk_select(name, text):
            opts = "".join(f"<option{' selected' if str(m) == values[name] else ''}>{m}</option>" for m in WALK_CHOICES)
            return f"<label>{text} <select name='{name}'>{opts}</select></label>"

        form_html = (
            "<form method='post' action='/resident'>"
            f"<label>Start stop {select('origin')}</label>"
            f"<label>Destination stop {select('destination')}</label>"
            f"<label>Date <input type='date' name='date' value='{esc(values['date'])}' required></label>"
            f"<label>Time at the destination (minutes) <input type='number' name='activity_min' min='1' "
            f"value='{esc(values['activity_min'])}' required></label>"
            f"<label>Leave after <input type='time' name='earliest_departure' "
            f"value='{esc(values['earliest_departure'])}' required></label>"
            f"<label>Home by <input type='time' name='return_deadline' "
            f"value='{esc(values['return_deadline'])}' required></label>"
            + walk_select("walk_home_min", "Walking between home and the start stop (minutes, each way)")
            + walk_select("walk_dest_min", "Walking between the destination stop and the destination (minutes, each way)")
            +             "<p><button type='submit'>Check this outing</button></p></form>"
        )
        if not form:
            return form_html
        try:
            outing = {
                "outing_id": "resident",
                "date": date.fromisoformat(values["date"]).isoformat(),
                "origin": values["origin"],
                "destinations": [{"stop": values["destination"], "activity_min": int(values["activity_min"])}],
                "earliest_departure": values["earliest_departure"],
                "return_deadline": values["return_deadline"],
                "walk_home_min": int(values["walk_home_min"]),
                "walk_dest_min": int(values["walk_dest_min"]),
                "max_transfers": 0,
            }
        except ValueError:
            return form_html + "<p class='note'>Please check the date and the minutes.</p>"
        return form_html + result_card(run(conn, feed_id, outing), readings)

    def planner(conn, feed_id):
        readings = readings_for(conn, feed_id)
        rows = []
        for o in list_outings(outings_dir):
            r = run(conn, feed_id, o)
            d = o["destinations"][0]
            rows.append(
                f"<tr><td>{esc(o['outing_id'])}</td><td>{esc(o['date'])}</td>"
                f"<td>{esc(label(o['origin'], readings))} → {esc(label(d['stop'], readings))}, {esc(d['activity_min'])} min, "
                f"{esc(o['earliest_departure'])}–{esc(o['return_deadline'])}</td>"
                f"<td class='{esc(r['status'])}'>{esc(r['status'])}<br>{esc(r['reason_code'])}</td>"
                f"<td>{esc(relabel(r['reason'], readings))}</td></tr>"
            )
        return (
            f"<p>{len(rows)} test outings from <code>outings/</code>, run through the same engine.</p>"
            "<table><thead><tr><th>Outing</th><th>Date</th><th>From → to, time there, leave after–home by</th><th>Result</th><th>Reason</th></tr>"
            f"</thead><tbody>{''.join(rows)}</tbody></table>"
        )

    def app(environ, start_response):
        path = environ.get("PATH_INFO", "/")
        method = environ.get("REQUEST_METHOD", "GET")
        form = {}
        if method == "POST":
            size = int(environ.get("CONTENT_LENGTH") or 0)
            form = parse_qs(environ["wsgi.input"].read(size).decode("utf-8"))

        def send(status, body):
            start_response(status, [("Content-Type", "text/html; charset=utf-8")])
            return [body]

        if path == "/":
            return send("200 OK", page("Life Without Driving", "<p>Choose a workspace above.</p>", note))
        if path not in ("/resident", "/planner"):
            return send("404 Not Found", page("Not found", ""))
        try:
            conn = open_database(db_path)
        except FileNotFoundError as e:
            return send("500 Internal Server Error", page("No data", f"<p>{esc(e)}</p>"))
        with conn:
            feeds = feed_ids(conn)
            if len(feeds) != 1:
                return send("500 Internal Server Error",
                            page("No data", f"<p>Expected one feed in the database, found {len(feeds)}.</p>"))
            if path == "/resident":
                return send("200 OK", page("Resident: check an outing", resident(conn, feeds[0], form), note))
            return send("200 OK", page("Planner: test outings", planner(conn, feeds[0]), note))

    return app
