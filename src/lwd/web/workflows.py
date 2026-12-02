"""Connect the existing engines to planner screens without changing stored evidence."""
from datetime import date
from fractions import Fraction
import hashlib
import html
import json

from lwd.data.outings import load_fictional_checks, load_scenario
from lwd.data.timetable import load_day, load_trips
from lwd.engine.groups import group_checks
from lwd.engine.inputs import validate_outing
from lwd.engine.journey import check_outing
from lwd.engine.scenarios import apply_changes, compare, validate_scenario
from lwd.explain import input_only
from lwd.text.romaji import relabel

SCENARIOS = {
    's1-remove-ks-1135': 'Remove the 11:35 KS trip',
    's2-saturday-ks-1805': 'Add the 18:05 KS trip on Saturdays',
}
GROUPINGS = ('area', 'time_band', 'purpose', 'area,time_band', 'area,purpose', 'time_band,purpose', 'area,time_band,purpose')
_DIMENSION_LABELS = {'area': 'Origin area', 'time_band': 'Earliest departure', 'purpose': 'Outing purpose'}
GROUPING_LABELS = {by: ' + '.join(_DIMENSION_LABELS[part] for part in by.split(',')) for by in GROUPINGS}
_OUTCOME_LABELS = {'works_by_timetable': 'Works by the published timetable',
                   'no_suitable_journey': 'No suitable journey', 'unable_to_determine': 'Unable to determine'}
_COMPARISON_LABELS = {'improved': 'Improved', 'worsened': 'Worsened', 'unchanged': 'Unchanged', 'unresolved': 'Unresolved'}
_GROUP_VALUES = {'hospital': 'Hospital visit', 'shopping': 'Shopping', 'office': 'Office / errands',
                 'leisure': 'Leisure', 'other': 'Other', 'unspecified': 'Prefer not to say',
                 'unassigned': 'Other / unassigned',
                 'morning': 'Morning (before 10:00)', 'midday': 'Midday (10:00–13:59)',
                 'afternoon': 'Afternoon (14:00–17:59)', 'evening': 'Evening (from 18:00)'}


def digest(value):
    return hashlib.sha256(json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(',', ':')).encode()).hexdigest()


def compare_snapshot(conn, selected, snapshot, root, scenario_id):
    if scenario_id not in SCENARIOS:
        raise ValueError('Choose one of the two prepared scenarios.')
    scenario = validate_scenario(load_scenario(root / 'scenarios' / (scenario_id + '.json')))
    trips, days, checked, inputs = load_trips(conn, selected), {}, [], []
    for row in snapshot['rows']:
        outing = validate_outing(input_only(row['outing']))
        inputs.append(outing)
        if outing['date'] not in days:
            days[outing['date']] = load_day(conn, selected, date.fromisoformat(outing['date']))
        changed = apply_changes(days[outing['date']], scenario['changes'], trips)
        checked.append((outing['outing_id'], row['result'], check_outing(outing, changed)))
    scenario_evidence = {k: scenario[k] for k in ('scenario_id', 'title', 'changes', 'description', 'source') if k in scenario}
    return {'baseline_id': snapshot['baseline_id'], 'contract_version': snapshot['contract_version'],
            'feed': snapshot['feed'], 'scenario': scenario_evidence, 'scenario_sha256': digest(scenario_evidence),
            'inputs': inputs, 'comparison': compare(scenario, checked)}


def grouped_evidence(conn, selected, root, by, meta):
    if by not in GROUPINGS:
        raise ValueError('Choose a supported grouping.')
    records = load_fictional_checks(root / 'fictional' / 'checks.json')
    days, rows = {}, []
    for record in records:
        outing = validate_outing(record['outing'])
        if outing['date'] not in days:
            days[outing['date']] = load_day(conn, selected, date.fromisoformat(outing['date']))
        rows.append({'check_id': record['check_id'], 'area': record['area'], 'purpose': record['purpose'],
                     'earliest_departure': outing['earliest_departure'],
                     'status': check_outing(outing, days[outing['date']])['status']})
    return {'source': 'sample_checks', 'feed': meta, 'fictional_source_sha256': digest(records),
            'groups': group_checks(rows, by=tuple(by.split(',')), k=5)}


def esc(value):
    return html.escape(str(value), quote=True)


def explanation_card(answer, readings=None):
    # Never display raw provider errors or rejected replies: they may contain secrets or untrusted claims.
    title = 'AI explanation' if answer['source'] == 'ai' else 'Fixed explanation'
    text = f"<section class='panel'><h2>{title}</h2>"
    if answer['source'] != 'ai':
        text += ('<p class="note">The calculated result is still available. AI could not provide a verified answer '
                 'to this request. The summary below covers only the existing calculation.</p>')
    readings = readings or {}
    text += ''.join('<p>' + esc(relabel(part, readings)).replace('\n', '<br>') + '</p>' for part in answer['text'].split('\n\n'))
    if answer.get('uncertain'):
        text += '<h3>Not known</h3><ul>' + ''.join('<li>' + esc(relabel(item, readings)) + '</li>' for item in answer['uncertain']) + '</ul>'
    if answer.get('cited_fields'):
        text += ('<details class="evidence"><summary>Evidence used</summary><p class="fine">Fields in the calculated '
                 'evidence used for this explanation.</p><ul class="code">'
                 + ''.join('<li>' + esc(field) + '</li>' for field in answer['cited_fields']) + '</ul></details>')
    return text + '</section>'


def question_fields():
    return ("<label>Question about these results (optional)<input name='question' maxlength='1000' "
            "placeholder='What does this result mean?'></label><label>Explanation language<select name='lang'>"
            "<option value='en'>English</option><option value='ja'>日本語</option></select></label>")


def question_options(form):
    question = form.get('question', '').strip()
    lang = form.get('lang', 'en')
    if len(question) > 1000 or lang not in ('en', 'ja'):
        raise ValueError('Use a question of at most 1000 characters and English or Japanese.')
    return {'question': question or None, 'lang': lang}


def _count(value):
    return type(value) is int and value >= 0


def _percentage(count, total):
    return f'{100 * count / total:.1f}'.rstrip('0').rstrip('.') + '%'


def comparison_table(data, result_card, readings):
    comparison = data['comparison']
    body = '<section class="panel"><h2>What changed?</h2>'
    counts = comparison.get('counts', {})
    if not all(_count(counts.get(label)) for label in _COMPARISON_LABELS):
        body += '<p class="note">Comparison counts are unavailable. Shares cannot be calculated.</p>'
    else:
        total = sum(counts[label] for label in _COMPARISON_LABELS)
        if not total:
            body += '<p class="note">No outings to compare. There is no denominator for a share.</p>'
        else:
            body += '<div class="comparison-grid">'
            for label, title in _COMPARISON_LABELS.items():
                count = counts[label]
                body += (f'<div class="metric {label}"><strong>{count}</strong><span>{title}</span>'
                         f'<span class="metric-percentage">{count} of {total} outings ({_percentage(count, total)})</span></div>')
            body += ('</div><p class="fine">Shares use all ' + str(total) + ' reference outings, including unresolved outings; '
                     'percentages are rounded. These are outings, not resident or passenger counts.</p>')
    body += ('<p>Unresolved does not mean unchanged: at least one result is unknown, so the effect cannot be determined.</p>'
             '<p class="fine">Same outing inputs; before is the saved baseline. Improved or worsened can also mean '
             'an earlier or later home time, or a later or earlier start when home time is the same, even when both trips fit.</p>')
    title = data.get('scenario', {}).get('title')
    if title:
        body += '<h3>' + esc(relabel(title, readings)) + '</h3>'
    description = data.get('scenario', {}).get('description')
    if description:
        body += '<h3>The timetable change being tested</h3><p>' + esc(relabel(description.replace('Fictional; not a city proposal.', 'Planning scenario.'), readings)) + '</p>'
    body += '<h3>Why each outing changed</h3><p>Open an outing to compare the supplied reasons and journey details.</p>'
    for row in comparison['outings']:
        label = _COMPARISON_LABELS.get(row['label'], row['label'])
        after_reason = row['after'].get('reason')
        body += f"<details class='card'><summary>{esc(row['outing_id'])} · {esc(label)}"
        if after_reason:
            body += ' — ' + esc(relabel(after_reason, readings))
        body += '</summary><p><strong>Before the change:</strong> ' + esc(relabel(row['before'].get('reason') or 'Reason unavailable.', readings)) + '</p>'
        body += '<p><strong>With the change:</strong> ' + esc(relabel(after_reason or 'Reason unavailable.', readings)) + '</p>'
        body += '<p class="fine">Comparison record: ' + esc(relabel(row['why'], readings)) + '</p>'
        body += '<h3>Published baseline</h3>' + result_card(row['before'], readings)
        body += '<h3>Scenario</h3>' + result_card(row['after'], readings) + '</details>'
    return body + '</section>'


def group_panel(evidence, by, action, readings=None, source='reports'):
    """Source-aware controls and downloads; the caller supplies already suppressed groups."""
    sources = {'reports': ('resident_reports', 'Resident-shared checks'),
               'sample': ('sample_checks', 'Sample checks (generated)')}
    if source not in sources or by not in GROUPINGS:
        raise ValueError('Choose a supported check source and grouping.')
    if evidence.get('source', 'sample_checks') != sources[source][0]:
        raise ValueError('The selected check source does not match the grouped evidence.')
    body = "<section id='area-patterns' class='panel'><h2>Area patterns</h2>"
    body += '<p>Compare outing checks by area, departure time or purpose.</p>'
    body += f"<form class='filters' method='get' action='{esc(action)}'><label>Check source<select name='source'>"
    body += ''.join(f"<option value='{key}'{' selected' if source == key else ''}>{title}</option>"
                    for key, (_, title) in sources.items())
    body += "</select></label><label>Group checks by<select name='by'>"
    body += ''.join(f"<option value='{g}'{' selected' if by == g else ''}>{esc(GROUPING_LABELS[g])}</option>"
                    for g in GROUPINGS)
    body += "</select></label><button>Show groups</button></form>" + groups_table(evidence, readings)
    body += (f"<div class='actions'><a class='button secondary' href='/planner/groups?by={esc(by)}"
             f"&amp;source={source}&amp;export=1'>Download grouped evidence</a></div></section>")
    return body


def groups_table(evidence, readings=None):
    data = evidence['groups']
    readings = readings or {}
    is_shared = evidence.get('source') == 'resident_reports'
    source = 'reports' if is_shared else 'sample'
    columns = data['by'] + ['checks', *_OUTCOME_LABELS]
    headings = {**_DIMENSION_LABELS, 'checks': 'Checks shown', **_OUTCOME_LABELS}
    source_label = 'Resident-shared checks' if is_shared else 'Sample data'
    body = ('<p class="fine"><strong>' + source_label + '</strong> · Outing checks, not resident counts.</p>'
            '<p>Groups with at least ' + esc(data['k']) + ' checks are shown.</p>')
    hidden_label = 'group' if data['hidden_groups'] == 1 else 'groups'
    body += f"<p><strong>{esc(data['shown_checks'])} checks shown · {esc(data['hidden_groups'])} {hidden_label} hidden</strong></p>"
    shared_note = ('Only checks explicitly shared with the planner enter this collection. '
                   'Refreshing this view includes new shares for the selected timetable version. '
                   'Identical shares from the same account are counted once. ' if is_shared else '')
    body += ('<details class="source-box"><summary>How to read these groups</summary>'
             '<p>Percentages use each row\'s checks, including unknown results, and are rounded. '
             'Totals and summaries cover shown groups only; hidden checks are not included.</p>'
             '<p>Groups below the display threshold are hidden. Hidden groups reveal no locations, outcomes or sizes. '
             'An empty view does not mean that no outings were checked, or that all journeys failed.</p>'
             '<p>Counts alone do not explain why journeys fail. These are checks, not people. '
             'These checks are separate from the reference baseline. '
             + shared_note + 'Private saved outings are kept separately and do not update these counts.</p></details>')
    if not data['groups']:
        if data['hidden_groups']:
            body += ('<div class="note"><p><strong>No groups meet the display threshold.</strong> '
                     'Try a broader grouping:</p>'
                     f'<div class="actions"><a href="/planner/groups?by=area&amp;source={source}">By origin area</a> '
                     f'<a href="/planner/groups?by=time_band&amp;source={source}">By earliest departure</a> '
                     f'<a href="/planner/groups?by=purpose&amp;source={source}">By purpose</a></div></div>')
        else:
            body += ('<p class="note">No shared checks are available for this timetable version yet. '
                     'Residents can choose “Share with planner” after calculating an outing.</p>' if is_shared else
                     '<p class="note">No checks are available for this view.</p>')
        return body
    if data['by'] == ['area'] and all(_valid_group(group) for group in data['groups']):
        largest = max(Fraction(group['no_suitable_journey'], group['checks']) for group in data['groups'])
        leaders = [group for group in data['groups'] if Fraction(group['no_suitable_journey'], group['checks']) == largest]
        body += '<p><strong>Highest share with no suitable journey:</strong> '
        body += '; '.join(esc(relabel(_GROUP_VALUES.get(group['area'], group['area']), readings)) + f": {group['no_suitable_journey']} of {group['checks']} checks "
                         f"({_percentage(group['no_suitable_journey'], group['checks'])})" for group in leaders) + '.</p>'
    body += "<div class='table-wrap'><table><caption>Outing checks by group</caption><thead><tr>"
    body += ''.join('<th scope="col">' + esc(headings[c]) + '</th>' for c in columns) + '</tr></thead><tbody>'
    for group in data['groups']:
        body += '<tr>'
        valid = _valid_group(group)
        for column in columns:
            value = group.get(column)
            cell = esc(relabel(str(_GROUP_VALUES.get(value, value)), readings)) if column in data['by'] else esc(value if value is not None else 'Unknown')
            if column in _OUTCOME_LABELS and valid:
                cell += ' (' + _percentage(value, group['checks']) + ')'
            body += '<td>' + cell + '</td>'
        body += '</tr>'
    return body + '</tbody></table></div>'


def _valid_group(group):
    return (all(_count(group.get(column)) for column in ('checks', *_OUTCOME_LABELS))
            and group['checks'] > 0 and sum(group[column] for column in _OUTCOME_LABELS) == group['checks'])
