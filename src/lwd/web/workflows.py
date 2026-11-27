"""Connect the existing engines to planner screens without changing stored evidence."""
from datetime import date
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

SCENARIOS = {
    's1-remove-ks-1135': 'Remove the 11:35 KS trip',
    's2-saturday-ks-1805': 'Add the 18:05 KS trip on Saturdays',
}
GROUPINGS = ('area', 'time_band', 'purpose', 'area,time_band', 'area,purpose', 'time_band,purpose', 'area,time_band,purpose')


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
    return {'feed': meta, 'fictional_source_sha256': digest(records),
            'groups': group_checks(rows, by=tuple(by.split(',')), k=5)}


def esc(value):
    return html.escape(str(value), quote=True)


def explanation_card(answer):
    # Never display raw provider errors or rejected replies: they may contain secrets or untrusted claims.
    title = 'AI explanation' if answer['source'] == 'ai' else 'Fixed explanation'
    text = f"<section class='panel'><h2>{title}</h2><p>{esc(answer['text'])}</p>"
    if answer['source'] != 'ai':
        text += '<p class="fine">AI was unavailable or its answer did not pass the checks. The calculated result remains available.</p>'
    if answer.get('uncertain'):
        text += '<p>Not known: ' + esc('; '.join(answer['uncertain'])) + '</p>'
    if answer.get('cited_fields'):
        text += '<p class="code">Evidence fields: ' + esc(', '.join(answer['cited_fields'])) + '</p>'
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


def comparison_table(data, result_card, readings):
    comparison = data['comparison']
    body = '<section class="panel"><h2>What changed?</h2><p>' + esc(', '.join(f'{k}: {v}' for k, v in comparison['counts'].items())) + '</p>'
    body += '<p class="fine">Same outing inputs; before is the saved baseline. Improved/worsened can also mean an earlier/later home time when both trips fit. Unresolved means a result is unknown.</p>'
    for row in comparison['outings']:
        body += f"<details class='card'><summary>{esc(row['outing_id'])} · {esc(row['label'])}</summary><p>{esc(row['why'])}</p>"
        body += '<h3>Published baseline</h3>' + result_card(row['before'], readings)
        body += '<h3>Scenario</h3>' + result_card(row['after'], readings) + '</details>'
    return body + '</section>'


def groups_table(evidence):
    data = evidence['groups']
    columns = data['by'] + ['checks', 'works_by_timetable', 'no_suitable_journey', 'unable_to_determine']
    body = '<p>' + esc(data['label']) + '</p><p>Only groups with at least five checks are shown. Private saved outings do not update these generated examples.</p>'
    body += f"<p>Shown checks: {data['shown_checks']}; hidden groups: {data['hidden_groups']}.</p><div class='table-wrap'><table><thead><tr>"
    body += ''.join('<th>' + esc(c.replace('_', ' ')) + '</th>' for c in columns) + '</tr></thead><tbody>'
    for group in data['groups']:
        body += '<tr>' + ''.join('<td>' + esc(group[c]) + '</td>' for c in columns) + '</tr>'
    return body + '</tbody></table></div>'
