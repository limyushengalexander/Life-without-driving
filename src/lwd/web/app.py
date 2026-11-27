"""Authenticated midpoint WSGI workspaces; data access stays in the data layer.

Resident requests use the deterministic engine. Planner GETs read a prepared,
immutable snapshot, never resident histories or freshly recomputed test outings.
"""
from __future__ import annotations

import hashlib
import hmac
import html
import json
import secrets
import time
from contextlib import closing
from datetime import date
from http.cookies import CookieError, SimpleCookie
from pathlib import Path
from urllib.parse import parse_qs

from lwd.data import access
from lwd.data.baseline import feed_metadata, read_baseline, route_geometry, stop_locations
from lwd.data.timetable import feed_ids, load_day, open_database, stop_name_list, stop_readings
from lwd.engine.inputs import CONTRACT_VERSION, validate_outing
from lwd.engine.journey import check_outing
from lwd.text.romaji import label, relabel
from lwd.web.map_view import render_map
from lwd.explain import explain, explain_baseline, explain_comparison
from lwd.web.workflows import (SCENARIOS, GROUPINGS, compare_snapshot, grouped_evidence, explanation_card,
                               question_fields, question_options, comparison_table, groups_table)

STYLE = """
:root{color-scheme:light;--ink:#173e35;--muted:#607168;--line:#dce4da;--paper:#fbfcf8;--green:#1f6553}
*{box-sizing:border-box}body{margin:0;background:#f1f4ed;color:var(--ink);font-family:system-ui,-apple-system,'Segoe UI',sans-serif;line-height:1.6}
a{color:#246955;text-underline-offset:3px}a:hover{color:#123b31}button,input,select{font:inherit}button,a.button{display:inline-flex;align-items:center;justify-content:center;padding:11px 19px;border:1px solid var(--green);border-radius:8px;background:var(--green);color:white;font-weight:650;cursor:pointer;text-decoration:none}button:hover,a.button:hover{background:#174b3f;color:white}.secondary,a.secondary{background:transparent;color:var(--ink);border-color:#b4c8b7}.secondary:hover{background:#e4ebe0;color:var(--ink)}
input,select{display:block;width:100%;min-width:0;padding:11px 12px;border:1px solid #bccbbd;border-radius:7px;background:#fff;color:#253f34}input:focus,select:focus,button:focus-visible,a:focus-visible{outline:3px solid #ddb56b;outline-offset:3px}label{display:block;font-size:.9rem;font-weight:650}label small{display:block;font-weight:400;color:var(--muted);margin:4px 0 7px}
h1,h2,h3,p{margin-top:0}h1{font-family:Georgia,'Times New Roman',serif;font-weight:500;font-size:clamp(2rem,4vw,3.35rem);line-height:1.15;letter-spacing:-.025em;margin-bottom:16px}h2{font-size:1.35rem;line-height:1.3}h3{font-size:1rem}p{margin-bottom:14px}.muted,small{color:var(--muted)}
.topbar{background:#fffdf7;border-bottom:1px solid var(--line)}.topbar-inner{max-width:1200px;margin:auto;display:flex;align-items:center;justify-content:space-between;gap:24px;min-height:84px;padding:14px 28px}.brand{display:flex;gap:12px;align-items:center;text-decoration:none;color:var(--ink);font-weight:750;letter-spacing:-.02em}.brand-mark{width:38px;height:38px;border-radius:50%;background:var(--ink);display:grid;place-items:center;color:#f4e9c7;font-size:21px}.brand small{display:block;font-size:.63rem;letter-spacing:.15em;text-transform:uppercase;font-weight:500}nav{display:flex;align-items:center;gap:22px;font-size:.86rem}nav a{text-decoration:none;font-weight:600}.identity{font-size:.76rem;color:var(--muted)}nav form{margin:0}nav button{padding:6px 12px;font-size:.8rem}
main{max-width:1200px;margin:0 auto;padding:42px 28px 58px}.eyebrow{font-size:.73rem;letter-spacing:.16em;text-transform:uppercase;color:#526b5b;font-weight:750;margin:0 0 14px}.intro{max-width:740px;font-size:1.05rem;color:#52695b}.heading-row{display:flex;gap:28px;align-items:flex-start;justify-content:space-between}.tag{display:inline-block;padding:6px 12px;background:#e5ebdd;border:1px solid #cad7c3;border-radius:30px;font-size:.74rem;font-weight:650}
.panel,.card{background:var(--paper);border:1px solid var(--line);border-radius:14px;padding:26px;margin-top:22px}.panel h2,.card h2{margin-bottom:8px}.grid{display:grid;grid-template-columns:minmax(0,1.8fr) minmax(250px,1fr);gap:26px;align-items:start}.form-grid{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:21px 24px}.span-all{grid-column:1/-1}.section-label{font-size:.76rem;text-transform:uppercase;letter-spacing:.1em;color:#697d6c;border-bottom:1px solid var(--line);padding-bottom:10px;margin:6px 0 0}.actions{display:flex;align-items:center;gap:14px;flex-wrap:wrap;margin:24px 0 0}.actions p{margin:0;font-size:.82rem;color:var(--muted)}.steps{display:flex;gap:26px;list-style:none;padding:0;margin:28px 0 0;font-size:.83rem;color:#6c7b6e}.steps li{display:flex;gap:8px;align-items:center}.steps b{display:grid;place-items:center;border:1px solid #bacbb7;border-radius:50%;width:25px;height:25px;font-size:.75rem}.steps .active{color:var(--ink);font-weight:700}.steps .active b{background:var(--ink);color:white;border-color:var(--ink)}
.note{border-left:3px solid #c99d4e;padding:12px 16px;background:#f8f1df;color:#655334;font-size:.86rem;margin:20px 0}.error{border-left-color:#a44d37;background:#f8eae4;color:#763c2b}.aside{background:#e6ecde}.aside ul{padding-left:19px;font-size:.88rem;color:#4d6455}.aside li{margin:11px 0}.aside .number{font-family:Georgia,serif;font-size:2.5rem;color:#779068;line-height:1;margin-bottom:18px}.fine{font-size:.8rem;color:var(--muted)}
table{border-collapse:collapse;width:100%;font-size:.87rem}th,td{padding:13px 12px;border-bottom:1px solid var(--line);text-align:left;vertical-align:top}th{font-size:.75rem;font-weight:650;color:#52695a;background:#f0f4eb}tbody tr:last-child td,tbody tr:last-child th{border-bottom:0}.table-wrap{overflow:auto}.table-wrap table{min-width:760px}.details th{width:185px}.details td{overflow-wrap:anywhere}.details th,.details td{padding:10px 12px}.status{display:inline-block;border-radius:6px;padding:4px 8px;font-size:.74rem;font-weight:700;background:#e5ece6;color:#345f50}.works_by_timetable{border-left:4px solid #157263}.no_suitable_journey{border-left:4px solid #b34933}.unable_to_determine{border-left:4px solid #687580}.status.works_by_timetable{background:#e3f0e8;color:#155b4b}.status.no_suitable_journey{background:#f8e9e1;color:#9b3e29}.status.unable_to_determine{background:#e9edf0;color:#52616e}.result-title{display:flex;gap:14px;align-items:center;justify-content:space-between}.code{font-family:ui-monospace,monospace;font-size:.72rem;color:#627266;overflow-wrap:anywhere}.summary-grid{display:grid;grid-template-columns:repeat(3,1fr);gap:16px;margin-top:26px}.metric{padding:20px 22px;background:var(--paper);border:1px solid var(--line);border-radius:12px}.metric strong{display:block;font-size:2rem;line-height:1.2;margin-bottom:7px;font-weight:600}.metric span{font-size:.82rem}.filters{display:flex;gap:15px;align-items:end;flex-wrap:wrap;margin:20px 0}.filters label{flex:1;min-width:150px}.filters select{padding:8px 10px;font-size:.84rem}.filters button{padding:8px 15px}.metadata{display:grid;grid-template-columns:140px minmax(0,1fr);gap:6px 15px;font-size:.79rem;margin:14px 0}.metadata dt{color:#627366}.metadata dd{margin:0;overflow-wrap:anywhere}.source-box{margin-top:26px;padding-top:20px;border-top:1px solid var(--line)}.source-box summary{cursor:pointer;font-size:.88rem;font-weight:650}.login{max-width:850px;margin:12px auto 34px}.login .grid{grid-template-columns:1fr 1fr}.login .panel{margin:0;padding:32px}.login label{margin:17px 0}.login button{width:100%}.login-copy{padding:25px 14px 15px 0}.login-copy h1{font-size:2.7rem}.empty{padding:30px 8px;color:var(--muted)}footer{max-width:1144px;margin:0 auto;padding:20px 0 30px;border-top:1px solid var(--line);display:flex;justify-content:space-between;gap:20px;font-size:.74rem;color:#758172}details summary{cursor:pointer}details .card{margin:12px 0 0;padding:16px}td p{margin:5px 0}
@media(max-width:800px){.topbar-inner{padding:14px 20px;flex-wrap:wrap;gap:12px}nav{gap:16px;flex-wrap:wrap}.identity{display:none}main{padding:28px 20px 40px}.grid,.login .grid{grid-template-columns:1fr}.heading-row{display:block}.heading-row .tag{margin:2px 0 12px}.panel,.card{padding:20px}.login-copy{padding:0}.summary-grid{gap:9px}.metric{padding:15px 12px}.metric span{font-size:.74rem}footer{margin:0 20px}.metadata{grid-template-columns:110px minmax(0,1fr)}}
@media(max-width:480px){.form-grid{grid-template-columns:1fr}.steps{gap:12px;font-size:.74rem}.steps b{width:21px;height:21px}.brand{font-size:.9rem}nav{gap:12px;font-size:.8rem}.summary-grid{grid-template-columns:1fr}.metric{display:flex;align-items:center;gap:15px}.metric strong{margin:0;font-size:1.7rem}.metadata{display:block}.metadata dt{margin-top:9px}.details th{width:115px}.details th,.details td{padding:8px}footer{display:block}.result-title{display:block}}
"""
NOTE = ("Results describe the selected feed's published timetable, not a guarantee. One destination, with direct buses "
        "or at most one transfer each way. Home and destination walking minutes are supplied by you. "
        "Transfer walking is estimated from stop coordinates; walking routes, delays and Anna-car options are not assessed.")
ROMAJI_NOTE = " English stop names are romanized from official kana readings (a reading, not a translation)."
STATUSES = {"works_by_timetable": "Works by the published timetable", "no_suitable_journey": "No suitable journey",
            "unable_to_determine": "Unable to determine"}
FORM_FIELDS = ("origin", "destination", "date", "activity_min", "earliest_departure", "return_deadline", "walk_home_min", "walk_dest_min",
               "max_transfers", "appointment", "budget_yen")
WALK_CHOICES = (0, 5, 10, 15)


def esc(value):
    return html.escape("" if value is None else str(value), quote=True)


def hidden(name, value):
    return f"<input type='hidden' name='{esc(name)}' value='{esc(value)}'>"


def equal(first, second):
    return isinstance(first, str) and isinstance(second, str) and hmac.compare_digest(first.encode(), second.encode())


def unique_object(pairs):
    """Reject ambiguous duplicate JSON fields, including within nested objects."""
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError(f"Repeated JSON field: {key}.")
        result[key] = value
    return result


def invalid_constant(value):
    raise ValueError(f"Invalid JSON number: {value}.")


def page(title, body, session=None, eyebrow="Class project prototype", note=None):
    nav = "<a href='/login'>Sign in</a>"
    if session:
        nav = ("<a href='/resident'>Check an outing</a><a href='/resident/saved'>My saved outings</a>" if session["role"] == "resident"
               else "<a href='/planner'>Baseline</a><a href='/planner/scenarios'>Scenarios</a><a href='/planner/groups'>Grouped checks</a>")
        nav += (f"<span class='identity'>{esc(session['username'])} · {esc(session['role'])}</span>"
                f"<form method='post' action='/logout'>{hidden('csrf', session['csrf'])}<button class='secondary' type='submit'>Sign out</button></form>")
    heading = f"<p class='eyebrow'>{esc(eyebrow)}</p><h1>{esc(title)}</h1>" if title else ""
    return ("<!doctype html><html lang='en'><head><meta charset='utf-8'><meta name='viewport' content='width=device-width, initial-scale=1'>"
            f"<title>{esc(title or 'Life Without Driving')} · Life Without Driving</title><style>{STYLE}</style></head><body>"
            "<header class='topbar'><div class='topbar-inner'><a class='brand' href='/'><span class='brand-mark' aria-hidden='true'>↗</span>"
            f"<span>Life Without Driving<small>Time for the whole outing</small></span></a><nav>{nav}</nav></div></header>"
            f"<main>{heading}{body}" + (f"<p class='note'>{esc(note)}</p>" if note else "")
            + "</main><footer><span>Life Without Driving · Class project prototype</span><span>Fictional accounts and outings only · Timetable times in Japan local time</span></footer></body></html>").encode()


def provenance(meta):
    meta = meta or {}
    source = meta.get("source_url") or "Unknown"
    source_html = f"<a href='{esc(source)}' rel='noreferrer'>{esc(source)}</a>" if str(source).startswith(("https://", "http://")) else esc(source)
    entries = [("Source", source_html), ("Retrieved", esc(meta.get("retrieved_at") or "Unknown")),
               ("Service valid", f"{esc(meta.get('valid_from') or 'Unknown')} to {esc(meta.get('valid_to') or 'Unknown')}"),
               ("Licence", esc(meta.get("licence") or "Unknown")), ("Feed version", esc(meta.get("feed_version") or "Unknown")),
               ("Feed ID", esc(meta.get("feed_id") or "Unknown")), ("SHA-256", esc(meta.get("sha256") or "Unknown"))]
    return ("<details class='source-box' open><summary>Data source &amp; service dates</summary><dl class='metadata'>"
            + "".join(f"<dt>{key}</dt><dd>{value}</dd>" for key, value in entries) + "</dl></details>")


def result_card(result, readings):
    def leg(value):
        if not value:
            return "Not available"
        parts = [f"{esc(value['depart'])} → {esc(value['arrive'])}"]
        for ride in value.get("legs", []):
            parts.append(f"<p>{esc(label(ride['board'], readings))} {esc(ride['depart'])} → "
                         f"{esc(label(ride['alight'], readings))} {esc(ride['arrive'])} · Route {esc(ride['route_id'])}</p>")
        for change in value.get("transfers", []):
            parts.append(f"<p>Change at {esc(label(change['stop'], readings))}: {esc(change['wait_min'])} min between buses; "
                         f"minimum {esc(change['min_transfer_min'])} min, including estimated {esc(change['walk_m'])} m walking.</p>")
        if value.get("transfers"):
            backup = value.get("backup")
            parts.append(f"<p>Later connection: {esc(backup['depart'])} → {esc(backup['arrive'])} "
                         f"({'within the time limit' if backup['in_time'] else 'too late for the time limit'}).</p>"
                         if backup else "<p>No later connection identified in this timetable.</p>")
        return "".join(parts)
    activity, assumptions = result.get("activity"), result.get("assumptions", {})
    rows = [("Reason", esc(relabel(result["reason"], readings))),
            ("Leave home", esc(result["outward"].get("leave_home")) if result.get("outward") else "Not available"),
            ("Outward bus", leg(result.get("outward"))),
            ("Activity", f"{esc(activity['start'])} – {esc(activity['end'])}" if activity else "Not available"),
            ("Return bus", leg(result.get("return"))),
            ("Home", esc(result["return"].get("home")) if result.get("return") else "Not available"),
            ("Walking given", f"{esc(assumptions.get('walk_home_min', 'Unknown'))} min at home; {esc(assumptions.get('walk_dest_min', 'Unknown'))} min at the destination, each way."),
            ("Data version", esc(result.get("data_version") or "Unknown"))]
    fare = result.get("fare")
    if fare:
        def yen(value):
            return "Unknown" if value is None else f"¥{value}"
        rows.append(("Adult cash fare", esc(f"Outward: {yen(fare.get('outward_yen'))}; return: {yen(fare.get('return_yen'))}; Total: {yen(fare.get('total_yen'))}")))
        rows.append(("Fare basis", esc(fare.get("basis", "Unknown"))))
        if fare.get("unknown_routes"):
            rows.append(("Missing fare data", esc("Unknown routes: " + ", ".join(fare["unknown_routes"]))))
        day_pass = fare.get("day_pass")
        if day_pass:
            rows.append(("Covering day pass", esc(f"{day_pass['name']}: {yen(day_pass['price_yen'])}"
                         + ("; cheaper than cash" if day_pass['cheaper'] else "; not shown to be cheaper than cash")
                         + f". Source: {day_pass.get('source') or 'Unknown'}")))
        for note in fare.get("notes", []):
            rows.append(("Fare note", esc(note)))
    for note in result.get("notes", []):
        rows.append(("Journey assumption", esc(note)))
    status = result["status"]
    return (f"<section class='card {esc(status)}'><div class='result-title'><h2>{esc(STATUSES.get(status, status))}</h2>"
            f"<span class='tag'>Calculated from the timetable</span></div><p class='code'>{esc(status)} · {esc(result['reason_code'])}</p><table class='details'>"
            + "".join(f"<tr><th scope='row'>{key}</th><td>{value}</td></tr>" for key, value in rows) + "</table></section>")


def outing_summary(outing, readings):
    destination = outing["destinations"][0]
    rows = [("From", label(outing["origin"], readings)), ("To", label(destination["stop"], readings)),
            ("Date", outing["date"] + " · Japan local time"),
            ("Time window", outing["earliest_departure"] + " leave after → " + outing["return_deadline"] + " home by"),
            ("Time there", f"{destination['activity_min']} minutes"),
            ("Walking each way", f"Home: {outing['walk_home_min']} min · Destination: {outing['walk_dest_min']} min"),
            ("Transfers each way", outing.get("max_transfers", 0)),
            ("Appointment", destination.get("appointment") or "No fixed appointment; activity starts on arrival"),
            ("Budget", f"¥{outing['budget_yen']}" if "budget_yen" in outing else "No budget limit; show published fares")]
    return "<table class='details'>" + "".join(f"<tr><th scope='row'>{key}</th><td>{esc(value)}</td></tr>" for key, value in rows) + "</table>"


def steps(current):
    return "<ol class='steps'>" + "".join(f"<li{' class=active' if i == current else ''}><b>{i}</b>{name}</li>" for i, name in enumerate(("Describe", "Confirm", "Check"), 1)) + "</ol>"


def make_app(db_path: Path | str, outings_dir: Path | str, romaji: bool = False,
             store_path: Path | str | None = None, feed_id: str | None = None, ai=None):
    """Setup and baseline preparation are explicit CLI actions, never GET side effects.

    outings_dir remains for CLI compatibility. Cookies gain Secure on HTTPS.
    """
    store = Path(store_path) if store_path is not None else Path(db_path).with_name("app.sqlite")
    signing_key = secrets.token_bytes(32)
    project_root = Path(outings_dir).parent
    note = NOTE + (ROMAJI_NOTE if romaji else "")

    def signature(text):
        return hmac.new(signing_key, text.encode(), hashlib.sha256).hexdigest()

    def login_nonce():
        payload = f"{int(time.time())}.{secrets.token_urlsafe(24)}"
        return payload + "." + signature("login:" + payload)

    def valid_nonce(token):
        try:
            stamp, random, signed = token.split(".")
            return 0 <= time.time() - int(stamp) < 600 and equal(signed, signature(f"login:{stamp}.{random}"))
        except (ValueError, AttributeError):
            return False

    def confirmed_token(session, outing, meta, stamp=None):
        stamp = str(int(time.time())) if stamp is None else stamp
        content = json.dumps([session["csrf"], outing, meta["feed_id"], meta.get("sha256"), stamp], sort_keys=True, separators=(",", ":"), ensure_ascii=False)
        return stamp + "." + signature("confirm:" + content)

    def confirmed(token, session, outing, meta):
        try:
            stamp, _ = token.split(".")
            return 0 <= time.time() - int(stamp) < 1800 and equal(token, confirmed_token(session, outing, meta, stamp))
        except (ValueError, AttributeError):
            return False

    def selected_feed(conn):
        feeds = feed_ids(conn)
        if feed_id:
            if feed_id not in feeds:
                raise ValueError("The selected feed is not in the timetable database.")
            return feed_id
        if len(feeds) != 1:
            raise ValueError("Select one imported feed with --feed-id before starting the demo.")
        return feeds[0]

    def readings_for(conn, selected):
        return stop_readings(conn, selected) if romaji else {}

    def run(conn, selected, outing, meta):
        result = check_outing(outing, load_day(conn, selected, date.fromisoformat(outing["date"])))
        return {**result, "data": meta, "contract_version": CONTRACT_VERSION}

    def login_form(csrf, error=None):
        alert = f"<p class='note error' role='alert'>{esc(error)}</p>" if error else ""
        return ("<section class='login'><div class='grid'><div class='login-copy'><p class='eyebrow'>The midpoint demonstration</p>"
                "<h1>A bus ride is only part of the outing.</h1><p class='intro'>Check the journey out, the time you need there, and whether you can get home.</p>"
                "<p class='fine'>Residents check and save their own fictional outings. Planners inspect a separate, versioned set of test outings.</p>"
                "<span class='tag'>Published timetable · Code-calculated results</span></div><div class='panel'><h2>Sign in to your workspace</h2>"
                f"<p class='fine'>Use a fictional demo account prepared on this computer.</p>{alert}<form method='post' action='/login'>{hidden('csrf', csrf)}"
                "<label>Username<input name='username' autocomplete='username' maxlength='40' required></label>"
                "<label>Password<input type='password' name='password' autocomplete='current-password' maxlength='128' required></label>"
                "<div class='actions'><button type='submit'>Sign in</button></div></form><p class='fine' style='margin-top:20px'>This prototype stores fictional cases only.</p></div></div></section>")

    def resident_form(conn, selected, session, values=None, error=None):
        values = {"origin": "", "destination": "", "date": "", "activity_min": "60", "earliest_departure": "09:00", "return_deadline": "13:00",
                  "walk_home_min": "0", "walk_dest_min": "0", "max_transfers": "0", "appointment": "", "budget_yen": "", **(values or {})}
        names, readings = stop_name_list(conn, selected), readings_for(conn, selected)
        def stop_select(field, title):
            options = "".join(f"<option value='{esc(name)}'{' selected' if name == values[field] else ''}>{esc(label(name, readings))}</option>" for name in names)
            return f"<label>{title}<small>Select a published bus stop.</small><select name='{field}' required><option value=''>Choose a stop</option>{options}</select></label>"
        def field(name, title, kind, description, extra="", required=True):
            return f"<label>{title}<small>{description}</small><input type='{kind}' name='{name}' value='{esc(values[name])}' {extra}{' required' if required else ''}></label>"
        def walk_select(name, title):
            options = "".join(f"<option value='{minutes}'{' selected' if str(minutes) == str(values[name]) else ''}>{minutes} minutes</option>" for minutes in WALK_CHOICES)
            return f"<label>{title}<small>Your estimate in minutes, each way.</small><select name='{name}'>{options}</select></label>"
        alert = f"<p class='note error' role='alert'>{esc(error)}</p>" if error else ""
        return ("<p class='intro'>Plan one fictional activity, with enough time to get there and come home. Review the assumptions before calculating.</p>"
                + steps(1) + alert + "<div class='grid'><section class='panel'>"
                f"<form method='post' action='/resident'>{hidden('csrf', session['csrf'])}{hidden('action', 'review')}"
                "<div class='form-grid'><h2 class='section-label span-all'>01 · Where you are going</h2>"
                + stop_select("origin", "Start stop") + stop_select("destination", "Destination stop")
                + "<h2 class='section-label span-all'>02 · The time you need</h2>"
                + field("date", "Outing date", "date", "Timetable times use Japan local time.")
                + field("activity_min", "Time at the destination", "number", "Minutes for your activity, excluding walking.", "min='1' max='1440'")
                + field("earliest_departure", "Leave home after", "time", "The earliest you can start your outing.")
                + field("return_deadline", "Be home by", "time", "Your latest acceptable arrival home.")
                + field("appointment", "Appointment time (optional)", "time", "Activity must start at this time; leave blank to start on arrival.", required=False)
                + "<h2 class='section-label span-all'>03 · Walking assumptions</h2>"
                + walk_select("walk_home_min", "Home ↔ start stop")
                + walk_select("walk_dest_min", "Stop ↔ destination")
                + "<h2 class='section-label span-all'>04 · Buses and budget</h2>"
                + "<label>Transfers each way<small>Allow direct buses only, or up to one change.</small><select name='max_transfers'>"
                + "".join(f"<option value='{value}'{' selected' if str(values['max_transfers']) == str(value) else ''}>{title}</option>"
                          for value, title in ((0, "Direct buses only"), (1, "Up to one transfer"))) + "</select></label>"
                + field("budget_yen", "Round-trip budget (optional)", "number", "Japanese yen. Blank means no budget check; 0 means a zero-yen budget.", "min='0' max='1000000' step='1'", required=False)
                + "</div><div class='actions'><button type='submit'>Review this outing →</button><p>Nothing is saved yet.</p></div></form></section>"
                "<aside class='panel aside'><div class='number'>Out. There. Home.</div><h2>The whole outing matters.</h2><ul>"
                "<li>One destination and a same-day return.</li><li>Direct buses or one transfer each way in the selected feed.</li><li>Home and destination walking use your minutes in both directions.</li>"
                "<li>Adult fares and a covering day pass are shown when published. The engine does not search for the cheapest route.</li>"
                "<li>Missing information remains unknown.</li></ul><p class='fine'>No real names, addresses or personal trip details. Use fictional examples for this class demonstration.</p>"
                "<a href='/resident/saved'>View my saved outings →</a></aside></div>")

    def normalized(form):
        unexpected = set(form) - set(FORM_FIELDS) - {"csrf", "action", "confirmation", "question", "lang"}
        if unexpected:
            raise ValueError("Unsupported form fields: " + ", ".join(sorted(unexpected)) + ".")
        return validate_outing({"outing_id": "resident", "origin": form.get("origin", ""), "date": form.get("date", ""),
                               "destinations": [{"stop": form.get("destination", ""), "activity_min": form.get("activity_min", ""),
                                                 "appointment": form.get("appointment", "")}],
                               "earliest_departure": form.get("earliest_departure", ""), "return_deadline": form.get("return_deadline", ""),
                               "walk_home_min": form.get("walk_home_min", "0"), "walk_dest_min": form.get("walk_dest_min", "0"),
                               "max_transfers": form.get("max_transfers", "0"), "budget_yen": form.get("budget_yen", "")})

    def action_form(form, session, confirmation, action, button, extra=""):
        values = "".join(hidden(key, form.get(key, "0" if key.startswith("walk_") or key == "max_transfers" else "")) for key in FORM_FIELDS)
        return (f"<form method='post' action='/resident'>{hidden('csrf', session['csrf'])}{values}{hidden('confirmation', confirmation)}"
                f"{hidden('action', action)}{extra}<button type='submit'>{button}</button></form>")

    def planner(conn, selected, snapshot, query):
        readings, rows = readings_for(conn, selected), snapshot["rows"]
        counts = {status: sum(row["result"]["status"] == status for row in rows) for status in STATUSES}
        filtered = rows
        for key in ("status", "origin", "date"):
            value = query.get(key, "")
            if value:
                filtered = [row for row in filtered if (row["result"].get(key) if key == "status" else row["outing"].get(key)) == value]
        order = query.get("sort", "outing")
        sorting = {"outing": lambda row: row["outing"]["outing_id"], "date": lambda row: row["outing"]["date"], "status": lambda row: row["result"]["status"]}
        filtered = sorted(filtered, key=sorting.get(order, sorting["outing"]))
        def options(items, selected_value, all_label):
            return f"<option value=''>{all_label}</option>" + "".join(f"<option value='{esc(value)}'{' selected' if value == selected_value else ''}>{esc(text)}</option>" for value, text in items)
        metrics = "<div class='summary-grid'>" + "".join(f"<div class='metric {status}'><strong>{counts[status]}</strong><span>{esc(text)}</span></div>" for status, text in STATUSES.items()) + "</div>"
        filters = ("<form class='filters' method='get' action='/planner'><label>Outcome<select name='status'>"
                   + options(STATUSES.items(), query.get("status"), "All outcomes") + "</select></label><label>Start stop<select name='origin'>"
                   + options(((name, label(name, readings)) for name in sorted({r['outing']['origin'] for r in rows})), query.get("origin"), "All starts")
                   + "</select></label><label>Outing date<select name='date'>"
                   + options(((day, day) for day in sorted({r['outing']['date'] for r in rows})), query.get("date"), "All dates")
                   + "</select></label><label>Sort by<select name='sort'>"
                   + "".join(f"<option value='{value}'{' selected' if value == order else ''}>{text}</option>" for value, text in (("outing", "Outing ID"), ("date", "Date"), ("status", "Outcome")))
                   + "</select></label><button type='submit'>Apply</button><a href='/planner'>Reset</a></form>")
        table_rows = []
        for row in filtered:
            outing, result = row["outing"], row["result"]
            destination = outing["destinations"][0]
            table_rows.append(f"<tr><td><a id='case-{esc(outing['outing_id'])}' href='#case-{esc(outing['outing_id'])}'>{esc(outing['outing_id'])}</a>"
                              f"<p class='fine'>{esc(outing['date'])}</p></td><td>{esc(label(outing['origin'], readings))}<br>→ {esc(label(destination['stop'], readings))}"
                              f"<p class='fine'>{esc(destination['activity_min'])} min there · {esc(outing['earliest_departure'])}–{esc(outing['return_deadline'])}</p></td>"
                              f"<td><span class='status {esc(result['status'])}'>{esc(STATUSES.get(result['status'], result['status']))}</span>"
                              f"<p class='code'>{esc(result['status'])}<br>{esc(result['reason_code'])}</p></td><td>{esc(relabel(result['reason'], readings))}"
                              f"<details><summary>Journey details</summary>{result_card(result, readings)}</details></td></tr>")
        table = ("<div class='table-wrap'><table><thead><tr><th>Test outing</th><th>Journey &amp; activity</th><th>Outcome</th><th>Evidence</th></tr></thead><tbody>"
                 + "".join(table_rows) + "</tbody></table></div>" if table_rows else "<p class='empty'>No test outings match these filters.</p>")
        return ("<div class='heading-row'><p class='intro'>Inspect the full journey for a fixed set of fictional test outings. Find the failed returns and the questions the data cannot answer.</p>"
                f"<span class='tag'>{len(rows)} baseline checks · Snapshot {esc(snapshot['baseline_id'][:12])}</span></div>"
                + metrics + "<section class='panel'><h2>Explore the baseline</h2><p class='fine'>Counts describe checks, not residents or transport demand. Private resident outings are separate.</p>"
                + filters + f"<p class='fine'>Showing {len(filtered)} of {len(rows)} test outings.</p><h2>Baseline map</h2>"
                + render_map(filtered, stop_locations(conn, selected), route_geometry(conn, selected), readings) + table
                + "</section><section class='panel'><h2>A reproducible starting point</h2>"
                f"<p class='fine'>Prepared {esc(snapshot['created_at'])} · Input contract {esc(snapshot['contract_version'])}. This stored snapshot does not change when a resident checks or saves an outing.</p>"
                f"<p class='code'>Baseline ID: {esc(snapshot['baseline_id'])}</p>" + provenance(snapshot["feed"]) + "</section>")

    def app(environ, start_response):
        path, method = environ.get("PATH_INFO", "/"), environ.get("REQUEST_METHOD", "GET").upper()
        is_api, session = path.startswith("/api/"), None

        def send(status, body, headers=(), as_json=False):
            data = json.dumps(body, ensure_ascii=False, allow_nan=False).encode() if as_json else body
            start_response(status, [("Content-Type", "application/json; charset=utf-8" if as_json else "text/html; charset=utf-8"),
                                    ("Content-Length", str(len(data))), ("Cache-Control", "no-store"), ("X-Content-Type-Options", "nosniff"),
                                    ("Referrer-Policy", "no-referrer"), ("Content-Security-Policy", "default-src 'none'; style-src 'unsafe-inline'; form-action 'self'; base-uri 'none'; frame-ancestors 'none'"), *headers])
            return [data]

        def error(status, message):
            return send(status, {"error": message} if is_api else page(status[4:], f"<p class='note error'>{esc(message)}</p>", session), as_json=is_api)

        def redirect(location, headers=()):
            return send("303 See Other", b"", [("Location", location), *headers])

        def cookie(name, value, max_age):
            secure = "; Secure" if environ.get("wsgi.url_scheme") == "https" else ""
            return ("Set-Cookie", f"{name}={value}; Path=/; Max-Age={max_age}; HttpOnly; SameSite=Strict{secure}")

        try:
            try:
                cookies = SimpleCookie(environ.get("HTTP_COOKIE", ""))
            except CookieError:
                cookies = SimpleCookie()
            session_token = cookies["lwd_session"].value if "lwd_session" in cookies else ""
            session = access.get_session(store, session_token)
            if path == "/":
                return redirect("/" + session["role"] if session else "/login")
            planner_routes = ("/planner", "/planner/scenarios", "/planner/groups", "/planner/export", "/planner/explain")
            known = path in ("/login", "/logout", "/resident", "/resident/saved", "/api/check", "/api/baseline", *planner_routes) or path.startswith(("/resident/saved/", "/api/saved/"))
            if not known:
                return error("404 Not Found", "This page does not exist.")
            allowed = ("GET", "POST") if path in ("/login", "/resident", "/planner/scenarios") else (("POST",) if path in ("/logout", "/api/check", "/planner/explain") else ("GET",))
            if method not in allowed:
                return error("405 Method Not Allowed", "That request method is not supported.")
            if path != "/login":
                if not session:
                    return error("401 Unauthorized", "Sign in to access this API.") if is_api else redirect("/login")
                required = "planner" if path in (*planner_routes, "/api/baseline") else "resident"
                if path != "/logout" and session["role"] != required:
                    return error("403 Forbidden", "This action is not available to your account role.")
            form, payload = {}, None
            if method == "POST":
                try:
                    length = int(environ.get("CONTENT_LENGTH") or "0")
                except ValueError:
                    return error("400 Bad Request", "Invalid request size.")
                if length < 0 or length > 65536:
                    return error("413 Content Too Large", "The request is too large.")
                raw = environ["wsgi.input"].read(length).decode("utf-8")
                if path == "/api/check":
                    if not equal(environ.get("HTTP_X_CSRF_TOKEN"), session["csrf"]):
                        return error("403 Forbidden", "The request could not be verified. Reload your workspace.")
                    payload = json.loads(raw, object_pairs_hook=unique_object, parse_constant=invalid_constant)
                    # JSON escapes can encode lone surrogates that UTF-8 cannot represent.
                    json.dumps(payload, ensure_ascii=False).encode("utf-8")
                else:
                    values = parse_qs(raw, keep_blank_values=True, max_num_fields=32, errors="strict")
                    if any(len(value) != 1 for value in values.values()):
                        return error("400 Bad Request", "Repeated form fields are not supported.")
                    form = {key: value[0] for key, value in values.items()}
                    if path != "/login" and not equal(form.get("csrf"), session["csrf"]):
                        return error("403 Forbidden", "The request could not be verified. Reload your workspace.")
            if path == "/login":
                if method == "GET":
                    nonce = login_nonce()
                    return send("200 OK", page("", login_form(nonce)), [cookie("lwd_login", nonce, 600)])
                nonce = cookies["lwd_login"].value if "lwd_login" in cookies else ""
                if not equal(form.get("csrf"), nonce) or not valid_nonce(nonce):
                    return error("403 Forbidden", "Reload the sign-in page and try again.")
                identity = access.authenticate(store, form.get("username", ""), form.get("password", ""))
                if not identity:
                    return send("401 Unauthorized", page("", login_form(nonce, "Sign-in failed. Check your credentials; after repeated attempts, wait five minutes.")))
                if session:
                    access.logout(store, session_token)
                return redirect("/" + identity["role"], [cookie("lwd_session", identity["token"], access.SESSION_TTL_SECONDS), cookie("lwd_login", "", 0)])
            if path == "/logout":
                access.logout(store, session_token)
                return redirect("/login", [cookie("lwd_session", "", 0)])
            if path == "/resident/saved":
                saved = access.list_saved_outings(store, session["user_id"])
                body = "<p class='intro'>Fictional outings saved to your account. These are separate from the planner baseline.</p>"
                if saved:
                    body += "<section class='panel'><table><tr><th>Outing</th><th>Date</th><th>Result</th></tr>" + "".join(
                        f"<tr><td><a href='/resident/saved/{item['id']}'>{esc(item['outing']['origin'])} → {esc(item['outing']['destinations'][0]['stop'])}</a></td>"
                        f"<td>{esc(item['outing']['date'])}</td><td>{esc(STATUSES.get(item['result']['status'], item['result']['status']))}</td></tr>" for item in saved) + "</table></section>"
                else:
                    body += "<section class='panel'><p class='empty'>You have no saved outings yet.</p><a class='button' href='/resident'>Check a fictional outing →</a></section>"
                return send("200 OK", page("My saved outings", body, session, "Resident workspace"))
            if path.startswith(("/resident/saved/", "/api/saved/")):
                try:
                    saved_id = int(path.rsplit("/", 1)[1])
                except ValueError:
                    return error("404 Not Found", "That saved outing was not found.")
                if not 1 <= saved_id <= 2**63 - 1:
                    return error("404 Not Found", "That saved outing was not found.")
                saved = access.get_saved_outing(store, session["user_id"], saved_id)
                if not saved:
                    return error("404 Not Found", "That saved outing was not found.")
                if is_api:
                    return send("200 OK", saved, as_json=True)
                with closing(open_database(db_path)) as conn:
                    readings = readings_for(conn, saved["result"].get("data", {}).get("feed_id") or selected_feed(conn))
                body = (f"<p class='fine'>Saved {esc(saved['created_at'])}. This is your private fictional case.</p><section class='panel'>"
                        + outing_summary(saved["outing"], readings) + "</section>" + result_card(saved["result"], readings)
                        + provenance(saved["result"].get("data")) + "<div class='actions'><a href='/resident/saved'>← My saved outings</a><a class='button' href='/resident'>Check another outing</a></div>")
                return send("200 OK", page("Your saved outing", body, session, "Resident workspace", note))
            with closing(open_database(db_path)) as conn:
                selected = selected_feed(conn)
                meta, readings = feed_metadata(conn, selected), readings_for(conn, selected)
                if path in (*planner_routes, "/api/baseline"):
                    snapshot = read_baseline(store)
                    if (not snapshot or snapshot["feed"]["feed_id"] != selected
                            or snapshot["feed"].get("sha256") != meta.get("sha256")):
                        return error("503 Service Unavailable", "Prepare the planner baseline for this feed version before opening the workspace.")
                    if is_api:
                        return send("200 OK", snapshot, as_json=True)
                    query = {key: values[0] for key, values in parse_qs(environ.get("QUERY_STRING", ""), max_num_fields=16, errors="strict").items()}
                    def download(data, name):
                        return send("200 OK", data, [("Content-Disposition", f'attachment; filename="{name}.json"')], as_json=True)
                    if path == "/planner/export":
                        return download(snapshot, "baseline-evidence")
                    if method == "POST" and form.get("baseline_id") != snapshot['baseline_id']:
                        return error("409 Conflict", "The baseline changed. Reload the planner page before continuing.")
                    baseline_fields = hidden('csrf', session['csrf']) + hidden('baseline_id', snapshot['baseline_id'])
                    if path == "/planner/groups":
                        by = query.get('by', 'area')
                        evidence = grouped_evidence(conn, selected, project_root, by, meta)
                        if query.get('export') == '1':
                            return download(evidence, "grouped-evidence")
                        body = "<form method='get'><label>Group by<select name='by'>" + ''.join(
                            f"<option value='{g}'{' selected' if by == g else ''}>{esc(g.replace(',', ' + ').replace('_', ' '))}</option>" for g in GROUPINGS)
                        body += "</select></label><button>Show groups</button></form><section class='panel'>" + groups_table(evidence) + '</section>'
                        body += f"<a class='button' href='/planner/groups?by={esc(by)}&amp;export=1'>Download grouped evidence</a>" + provenance(meta)
                        return send("200 OK", page("Fictional checks, grouped.", body, session, "Planner workspace", note))
                    if path == "/planner/scenarios":
                        choice = form.get('scenario', next(iter(SCENARIOS)))
                        body = "<p class='intro'>Test a fictional timetable change against the saved reference baseline. Published data and resident histories remain separate.</p>"
                        body += f"<p class='code'>Baseline {esc(snapshot['baseline_id'])} · {len(snapshot['rows'])} reference outings</p>"
                        body += f"<form class='panel' method='post'>{baseline_fields}<label>Timetable change<select name='scenario'>" + ''.join(
                            f"<option value='{key}'{' selected' if key == choice else ''}>{esc(title)}</option>" for key, title in SCENARIOS.items())
                        body += "</select></label>" + question_fields() + "<div class='actions'><button name='action' value='compare'>Compare</button><button name='action' value='explain'>Explain / ask</button><button name='action' value='export'>Download evidence</button></div></form>"
                        if method == 'POST':
                            action = form.get('action')
                            if action not in ('compare', 'explain', 'export'):
                                raise ValueError('Choose compare, explain or export.')
                            evidence = compare_snapshot(conn, selected, snapshot, project_root, choice)
                            if action == 'export':
                                return download(evidence, 'scenario-evidence')
                            body += comparison_table(evidence, result_card, readings)
                            if action == 'explain':
                                answer = explain_comparison(evidence['comparison'], ai, known_stops=stop_name_list(conn, selected), **question_options(form))
                                body += explanation_card(answer)
                        return send('200 OK', page('Compare timetable changes.', body + provenance(meta), session, 'Planner workspace', note))
                    body = planner(conn, selected, snapshot, query)
                    body += "<section class='panel'><h2>Ask about this baseline</h2><form method='post' action='/planner/explain'>" + baseline_fields + question_fields()
                    body += "<label>Include grouped fictional checks<select name='groups'><option value=''>Baseline only</option>" + ''.join(
                        f"<option value='{g}'>{esc(g.replace(',', ' + '))}</option>" for g in GROUPINGS) + "</select></label><button>Explain / ask</button></form></section><a class='button' href='/planner/export'>Download baseline evidence</a>"
                    if path == '/planner/explain':
                        groups = grouped_evidence(conn, selected, project_root, form['groups'], meta)['groups'] if form.get('groups') else None
                        answer = explain_baseline(snapshot, ai, groups=groups, known_stops=stop_name_list(conn, selected), **question_options(form))
                        body += explanation_card(answer)
                    return send("200 OK", page("See where an outing breaks.", body, session, "Planner workspace · Published timetable baseline", note))
                if path == "/api/check":
                    return send("200 OK", run(conn, selected, validate_outing(payload), meta), as_json=True)
                if method == "GET":
                    return send("200 OK", page("Make time for the whole outing.", resident_form(conn, selected, session), session, "Resident workspace", note))
                try:
                    outing = normalized(form)
                except ValueError as exc:
                    return send("400 Bad Request", page("Check your outing details", resident_form(conn, selected, session, form, str(exc)), session, "Resident workspace", note))
                action = form.get("action", "review")
                if action == "review":
                    confirmation = confirmed_token(session, outing, meta)
                    body = ("<p class='intro'>Check these details and the assumptions. The journey engine runs after you confirm.</p>"
                            + steps(2) + "<section class='panel'>" + outing_summary(outing, readings)
                            + f"<p class='note'>{esc(note)}</p><p class='fine'>Input contract {CONTRACT_VERSION}: one destination, same-day outing; transfers, appointment and budget as shown above.</p>"
                            + provenance(meta) + "<div class='actions'>" + action_form(form, session, confirmation, "calculate", "Confirm &amp; calculate →")
                            + "<a href='/resident'>Start again</a></div></section>")
                    return send("200 OK", page("Confirm your outing", body, session, "Resident workspace · Review"))
                if action not in ("calculate", "save", "explain") or not confirmed(form.get("confirmation"), session, outing, meta):
                    return error("400 Bad Request", "Review and confirm the current outing details before calculating or saving. Confirmations expire after 30 minutes.")
                result = run(conn, selected, outing, meta)
                if action == "save":
                    saved_id = access.save_outing(store, session["user_id"], outing, result)
                    return redirect(f"/resident/saved/{saved_id}")
                body = (steps(3) + "<section class='panel'>" + outing_summary(outing, readings) + "</section>" + result_card(result, readings)
                        + provenance(meta) + "<div class='actions'>" + action_form(form, session, form["confirmation"], "save", "Save to my outings")
                        + "<a class='button secondary' href='/resident'>Check another outing</a><p>Saving is optional and private to your account.</p></div>")
                body += "<section class='panel'><h2>Ask about this outing</h2>" + action_form(form, session, form['confirmation'], 'explain', 'Explain / ask', question_fields()) + '</section>'
                if action == 'explain':
                    answer = explain(outing, result, ai, known_stops=stop_name_list(conn, selected), **question_options(form))
                    body += explanation_card(answer)
                return send("200 OK", page("Your outing, checked.", body, session, "Resident workspace · Result", note))
        except UnicodeError:
            return error("400 Bad Request", "Use valid UTF-8 request text.")
        except RecursionError:
            return error("400 Bad Request", "The request is nested too deeply.")
        except ValueError as exc:
            return error("400 Bad Request", str(exc))
        except FileNotFoundError:
            return error("503 Service Unavailable", "The local demo data is not prepared. Complete the setup steps in the README.")

    return app
