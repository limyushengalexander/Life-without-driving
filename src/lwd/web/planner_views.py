"""Pure presentation for public context and planner-defined timetable comparisons."""

from __future__ import annotations

import html
import math
from urllib.parse import urlsplit

from lwd.text.romaji import relabel


def _esc(value) -> str:
    return html.escape(str(value), quote=True)


def _number(value) -> str:
    if type(value) not in (int, float) or not math.isfinite(value):
        return "Unknown"
    return f"{value:,}" if type(value) is int else f"{value:,.10g}"


def _count(value) -> str:
    return str(value) if type(value) is int and value >= 0 else "Unknown"


def _source_link(url, title) -> str:
    """Display source labels even when an unsafe/malformed URL cannot be linked."""
    safe = False
    if isinstance(url, str) and not any(char.isspace() or char in '<>"\'' for char in url):
        try:
            parsed = urlsplit(url)
            safe = parsed.scheme in ("https", "http") and bool(parsed.hostname) and not parsed.username and not parsed.password
        except ValueError:
            pass
    if safe:
        return f'<a href="{_esc(url)}" target="_blank" rel="noopener noreferrer">{_esc(title)}</a>'
    return _esc(title)


def context_card(context: dict) -> str:
    """Official, dated geography context; never combine it with generated checks."""
    body = ('<section class="panel city-context"><h2>' + _esc(context.get("title", "City context")) + '</h2><p>'
            + _esc(context.get("geography", "Geography unknown"))
            + ' · Official population and commuting statistics.</p>')
    if context.get("note"):
        body += ('<p>Citywide figures for the census years shown, separate from sample outing checks. '
                 'They do not measure current demand, bus ridership or residents affected by a timetable change.</p>')
    body += '<div class="comparison-grid context-grid">'
    for fact in context.get("facts", []):
        body += ('<div class="metric"><span>' + _esc(fact.get("label", "Public fact")) + '</span><strong>'
                 + _number(fact.get("value")) + '</strong><span>' + _esc(fact.get("unit", "Unit unknown"))
                 + ' · ' + (_esc(fact["year"]) if fact.get("year") is not None else 'Year unknown') + '</span>')
        if fact.get("source_title") or fact.get("source_url"):
            body += '<p class="fine">' + _source_link(fact.get("source_url"), fact.get("source_title") or "Source") + '</p>'
        if fact.get("note"):
            body += '<p class="fine">' + _esc(fact["note"]) + '</p>'
        body += '</div>'
    body += '</div><details class="source-box"><summary>Public sources and reference dates</summary>'
    body += '<p>Geography code: ' + _esc(context.get("geography_code", "Unknown"))
    body += ' · Source check: ' + _esc(context.get("checked_on", "Unknown")) + '</p>'
    for source in context.get("sources", []):
        body += '<p>' + _source_link(source.get("url"), source.get("title", "Source"))
        if source.get("publisher"):
            body += ' · ' + _esc(source["publisher"])
        if source.get("attribution"):
            body += '<br>' + _esc(source["attribution"])
        if source.get("licence"):
            body += '<br>' + _source_link(source.get("licence_url"), source["licence"])
        body += '</p>'
    return body + '</details></section>'


def _value(values, key, default="") -> str:
    value = values.get(key, default)
    return str(default if value is None else value)


def _select(name, title, choices, selected, *, required=False) -> str:
    body = f'<label>{_esc(title)}<select name="{_esc(name)}"' + (' required' if required else '') + '>'
    for value, text in choices:
        body += f'<option value="{_esc(value)}"' + (' selected' if str(value) == str(selected) else '') + f'>{_esc(text)}</option>'
    return body + '</select></label>'


def _trip_field(choices, values):
    trips = [("", "Choose a published trip")] + [(row["trip_id"], row["label"]) for row in choices]
    return _select("trip_id", "Published trip to change", trips, _value(values, "trip_id"), required=True)


def _question_fields(values):
    return ('<details><summary>Optional explanation question and language</summary>'
            '<label>Question about these results (optional)<input name="question" maxlength="1000" '
            'placeholder="What does this result mean?" value="' + _esc(_value(values, "question")) + '"></label>'
            + _select("lang", "Explanation language", [("en", "English"), ("ja", "日本語")], _value(values, "lang", "en"))
            + '</details>')


def custom_form(fields: str, choices: list[dict], values: dict) -> str:
    """fields is trusted CSRF/baseline HTML from the server; all form values escape."""
    return (
        '<section class="panel"><h2>Try your own timetable change</h2>'
        '<p>Change one published trip in a temporary timetable copy. Compare the same reference outing inputs '
        'before and after; the published baseline stays unchanged.</p>'
        '<form method="post" action="/planner/scenarios">' + fields
        + '<input type="hidden" name="scenario" value="custom"><div class="form-grid">'
        + _trip_field(choices, values)
        + _select("operation", "Change to test", [("remove_trip", "Remove this trip"), ("shift_trip", "Shift this trip's times"),
                                                   ("add_copy", "Add a copy on a service day")], _value(values, "operation", "shift_trip"))
        + '<label>Shift in minutes<small>Only for shifting a trip: negative is earlier; positive is later.</small>'
        '<input type="number" name="minutes" min="-60" max="60" step="1" value="'
        + _esc(_value(values, "minutes", "0")) + '"></label>'
        + _select("day", "Service day for an added copy", [("weekday", "Weekdays"), ("saturday", "Saturdays"),
                                                           ("sunday", "Sundays")], _value(values, "day", "saturday"))
        + '</div><p class="fine">An added copy keeps the selected trip\'s clock times and runs only on selected days '
        'with existing service and within timetable validity. It does not create service on a no-service holiday '
        'or a date outside the feed. The day choice applies only to adding a copy; a shift changes its existing times.</p>'
        + _question_fields(values)
        + '<div class="actions"><button name="action" value="compare">Compare change</button>'
        '<button name="action" value="explain">Explain comparison</button>'
        '<button name="action" value="export">Download comparison evidence</button></div></form></section>'
    )


def options_form(fields: str, choices: list[dict], values: dict) -> str:
    return (
        '<section class="panel"><h2>Compare timetable options</h2>'
        '<p>Choose one published trip and a shift range. Code checks the available options against the same '
        'reference outings and ranks their calculated effects.</p>'
        '<form method="post" action="/planner/options">' + fields + '<div class="form-grid">'
        + _trip_field(choices, values)
        + _select("max_shift", "Maximum shift earlier or later", [(str(value), f"{value} minutes") for value in range(0, 31, 5)],
                  _value(values, "max_shift", "15"))
        + '</div>' + _question_fields(values)
        + '<div class="actions"><button name="action" value="search">Compare options</button>'
        '<button name="action" value="explain">Explain highest-ranked option</button>'
        '<button name="action" value="export">Download options evidence</button></div></form></section>'
    )


def options_results(bundle: dict, readings: dict | None = None) -> str:
    """Show the engine's ranking without recomputing it or hiding negative effects."""
    candidates = bundle.get("candidates", [])
    readings = readings or {}
    body = '<section class="panel"><h2>Calculated option comparisons</h2>'
    body += ('<p>' + _count(len(candidates)) + ' options compared using the same outing inputs for '
             + _count(bundle.get("reference_outings")) + ' reference outings, not residents.</p>')
    if bundle.get("scope"):
        body += '<p>' + _esc(relabel(bundle["scope"], readings)) + '</p>'
    if not candidates:
        body += '<p>No valid candidate comparisons are available. No option can be ranked from these results.</p>'
    else:
        top = candidates[0]["evidence"]
        top_counts = top["comparison"]["counts"]
        if all(candidate["evidence"]["comparison"]["counts"].get("improved") == 0 for candidate in candidates):
            body += '<p><strong>No tested option improves an outing.</strong> Read harms and unresolved results before choosing any change.</p>'
        else:
            body += '<p><strong>Highest-ranked tested option: ' + _esc(relabel(top["scenario"]["title"], readings)) + '</strong></p>'
        body += ('<p>First-ranked option: ' + _count(top_counts.get("improved")) + ' improved, '
                 '<strong class="worsened" style="color:#9b3e29">' + _count(top_counts.get("worsened")) + ' worsened</strong>, '
                 + _count(top_counts.get("unchanged")) + ' unchanged, ' + _count(top_counts.get("unresolved")) + ' unresolved.</p>')
        body += ('<p>The best among the tested options is not a global optimum or a service recommendation. '
                 'The code ranks these comparisons; an AI explanation can describe their evidence. '
                 'Unresolved does not mean unchanged: the effect cannot be determined for those outings.</p>'
                 '<div class="table-wrap"><table><caption>All tested options, in calculated rank order</caption>'
                 '<thead><tr><th scope="col">Rank</th><th scope="col">Timetable option</th>'
                 '<th scope="col">Improved</th><th scope="col">Worsened</th><th scope="col">Unchanged</th>'
                 '<th scope="col">Unresolved</th></tr></thead><tbody>')
        for candidate in candidates:
            evidence = candidate["evidence"]
            counts = evidence["comparison"]["counts"]
            body += ('<tr><td>' + _count(candidate.get("rank")) + '</td><th scope="row">'
                     + _esc(relabel(evidence["scenario"]["title"], readings)) + '</th>')
            for key in ("improved", "worsened", "unchanged", "unresolved"):
                style = ' style="color:#9b3e29;font-weight:700"' if key == "worsened" else ''
                body += f'<td class="{key}"{style}>' + _count(counts.get(key)) + '</td>'
            body += '</tr>'
        body += '</tbody></table></div><details><summary>What each option changes</summary><ul>'
        for candidate in candidates:
            scenario = candidate["evidence"]["scenario"]
            body += '<li><strong>' + _esc(relabel(scenario["title"], readings)) + '</strong>'
            if scenario.get("description"):
                body += ': ' + _esc(relabel(scenario["description"].replace('Fictional; not a city proposal.', 'Planning scenario.'), readings))
            body += '</li>'
        body += '</ul></details>'
    skipped = bundle.get("skipped_candidates", [])
    if skipped:
        body += '<details><summary>Options not compared (' + _count(len(skipped)) + ')</summary><ul>'
        for skipped_item in skipped:
            reason = skipped_item.get("reason", "Reason unavailable") if isinstance(skipped_item, dict) else skipped_item
            body += '<li>' + _esc(relabel(str(reason), readings)) + '</li>'
        body += '</ul></details>'
    body += '<details class="source-box"><summary>Comparison versions</summary><dl class="metadata">'
    for key, title in (("baseline_id", "Baseline"), ("input_sha256", "Fixed inputs"), ("recommendation_id", "Option comparison")):
        body += '<dt>' + title + '</dt><dd class="code">' + _esc(bundle.get(key, "Unknown")) + '</dd>'
    return body + '</dl></details></section>'
