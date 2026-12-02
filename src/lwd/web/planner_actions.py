"""Bounded planner what-ifs: code calculates; stored inputs and results stay unchanged."""

from __future__ import annotations

from copy import deepcopy
from datetime import date
import hashlib
import json
from pathlib import Path
import re

from lwd.data.outings import load_scenario
from lwd.data.timetable import load_day, load_trips
from lwd.engine.inputs import validate_outing
from lwd.engine.journey import check_outing
from lwd.engine.scenarios import apply_changes, compare, validate_scenario
from lwd.explain import input_only
from lwd.text.romaji import relabel


_PREPARED = ('s1-remove-ks-1135', 's2-saturday-ks-1805')
_DAYS = {'weekday': ['monday', 'tuesday', 'wednesday', 'thursday', 'friday'],
         'saturday': ['saturday'], 'sunday': ['sunday']}
_SCENARIO_FIELDS = ('scenario_id', 'title', 'changes', 'description', 'source')
MAX_REFERENCE_OUTINGS = 16


def _digest(value):
    return hashlib.sha256(json.dumps(value, ensure_ascii=False, sort_keys=True,
                                     separators=(',', ':')).encode('utf-8')).hexdigest()


def _whole(value, name, minimum, maximum):
    if type(value) is int:
        number = value
    elif isinstance(value, str) and re.fullmatch(r'[+-]?\d{1,3}', value.strip()):
        number = int(value.strip())
    else:
        raise ValueError(f'{name} must be a whole number from {minimum} to {maximum}.')
    if not minimum <= number <= maximum:
        raise ValueError(f'{name} must be from {minimum} to {maximum}.')
    return number


def _clock(minutes):
    return 'time unavailable' if minutes is None else f'{minutes // 60:02}:{minutes % 60:02}'


def _trip_label(trip):
    first, last = trip.stops[0], trip.stops[-1]
    return (f'{trip.route_id} · {_clock(first.departure_min)} {first.stop_name} → '
            f'{_clock(last.arrival_min)} {last.stop_name}')


def _trip_labels(trips):
    """Disambiguate identical descriptions without guessing service from trip IDs."""
    groups = {}
    for trip in trips.values():
        groups.setdefault(_trip_label(trip), []).append(trip.trip_id)
    return {trip_id: label + (f' · variant {index}' if len(identities) > 1 else '')
            for label, identities in groups.items()
            for index, trip_id in enumerate(sorted(identities), 1)}


def trip_choices(conn, feed_id, readings=None):
    """Plain-text labels from published trips; the HTML caller must escape them."""
    trips = load_trips(conn, feed_id)
    labels = _trip_labels(trips)
    return [{'trip_id': trip.trip_id, 'label': relabel(labels[trip.trip_id], readings or {})}
            for trip in sorted(trips.values(), key=lambda t: (t.route_id, t.trip_id))]


def _custom(trips, feed_id, form):
    operation, trip_id = form.get('operation'), form.get('trip_id')
    if operation not in ('remove_trip', 'shift_trip', 'add_copy'):
        raise ValueError('Choose remove_trip, shift_trip or add_copy.')
    if not isinstance(trip_id, str) or trip_id not in trips:
        raise ValueError('Choose a trip from the selected published feed.')
    change = {'op': operation, 'trip_id': trip_id}
    label = _trip_labels(trips)[trip_id]
    if operation == 'remove_trip':
        title = 'Remove: ' + label
        description = 'Remove this trip on the dates when it runs; keep every other published trip unchanged.'
    elif operation == 'shift_trip':
        minutes = _whole(form.get('minutes'), 'Shift minutes', -60, 60)
        times = [value for stop in trips[trip_id].stops for value in (stop.arrival_min, stop.departure_min)
                 if value is not None]
        if any(not 0 <= value + minutes < 24 * 60 for value in times):
            raise ValueError('Shifted stop times must stay within the same day (00:00–23:59).')
        change['minutes'] = minutes
        title = f'Shift {minutes:+d} minutes: ' + label
        description = (f'Move every stop time of this trip by {minutes:+d} minutes on the dates when it runs. '
                       'Other trips, stops and outing conditions stay unchanged.')
    else:
        day = form.get('day')
        if not isinstance(day, str) or day not in _DAYS:
            raise ValueError('Choose weekday, saturday or sunday for the additional trip.')
        change.update(minutes=0, on=list(_DAYS[day]))
        title = f'Add a copy on {day} days: ' + label
        description = ('Copy this published trip with the same stop times, route and fares on the selected '
                       'days with existing service, within timetable validity. It does not add service to a '
                       'no-service holiday or a date outside the feed.')
    identity = _digest({'feed_id': feed_id, 'change': change})
    if operation == 'add_copy':
        change['new_trip_id'] = 'planner-copy-' + identity
        if change['new_trip_id'] in trips:
            raise ValueError('The generated trip identity already exists in the feed.')
    return validate_scenario({'scenario_id': 'custom-' + identity[:16], 'title': title, 'changes': [change],
                              'description': description,
                              'source': 'Planner-defined what-if using published trips; not a service commitment.'})


def custom_scenario(conn, feed_id, form):
    """One allowlisted form operation; arbitrary titles or expected answers are never accepted."""
    return _custom(load_trips(conn, feed_id), feed_id, form)


def _context(conn, feed_id, snapshot):
    if snapshot['feed']['feed_id'] != feed_id:
        raise ValueError('The stored baseline belongs to a different timetable feed.')
    inputs, before, days = [], [], {}
    for row in snapshot['rows']:
        outing = validate_outing(input_only(row['outing']))
        inputs.append(deepcopy(outing))
        before.append(deepcopy(row['result']))
        if outing['date'] not in days:
            days[outing['date']] = load_day(conn, feed_id, date.fromisoformat(outing['date']))
    return {'baseline_id': snapshot['baseline_id'], 'contract_version': snapshot['contract_version'],
            'feed': deepcopy(snapshot['feed']), 'inputs': inputs, 'before': before, 'days': days,
            'trips': load_trips(conn, feed_id), 'input_sha256': _digest(inputs)}


def _compare(context, scenario):
    clean = validate_scenario({key: deepcopy(scenario[key]) for key in _SCENARIO_FIELDS if key in scenario})
    if any(change['trip_id'] not in context['trips'] for change in clean['changes']):
        raise ValueError('A scenario trip is not in the selected published feed.')
    changed_days = {day: apply_changes(timetable, clean['changes'], context['trips'])
                    for day, timetable in context['days'].items()}
    checked = [(outing['outing_id'], deepcopy(before), check_outing(outing, changed_days[outing['date']]))
               for outing, before in zip(context['inputs'], context['before'])]
    return {'baseline_id': context['baseline_id'], 'contract_version': context['contract_version'],
            'feed': deepcopy(context['feed']), 'scenario': clean, 'scenario_sha256': _digest(clean),
            'inputs': deepcopy(context['inputs']), 'input_sha256': context['input_sha256'],
            'comparison': compare(clean, checked)}


def compare_defined(conn, feed_id, snapshot, scenario):
    """Compare a definition in memory against the saved before results, with no file writes."""
    return _compare(_context(conn, feed_id, snapshot), scenario)


def recommend_options(conn, feed_id, snapshot, root, trip_id, max_shift):
    """Rank at most 14 candidates on at most 16 reference outings; never call AI or save."""
    limit = _whole(max_shift, 'Maximum shift', 0, 30)
    if not 1 <= len(snapshot['rows']) <= MAX_REFERENCE_OUTINGS:
        raise ValueError('Recommendations require 1 to 16 reference outings in the stored baseline.')
    context = _context(conn, feed_id, snapshot)
    if not isinstance(trip_id, str) or trip_id not in context['trips']:
        raise ValueError('Choose a trip from the selected published feed.')
    scenarios = [load_scenario(Path(root) / 'scenarios' / (identity + '.json')) for identity in _PREPARED]
    skipped = []
    for size in range(5, limit + 1, 5):
        for minutes in (-size, size):
            try:
                scenarios.append(_custom(context['trips'], feed_id,
                                         {'operation': 'shift_trip', 'trip_id': trip_id, 'minutes': minutes}))
            except ValueError as exc:
                # This is only an impossible same-day shift of the already-validated selected trip.
                skipped.append({'minutes': minutes, 'reason': str(exc)})
    evidence = [_compare(context, scenario) for scenario in scenarios]
    evidence.sort(key=lambda item: (-item['comparison']['counts']['improved'],
                                    item['comparison']['counts']['worsened'], item['scenario']['scenario_id']))
    candidates = [{'rank': index, 'evidence': item} for index, item in enumerate(evidence, 1)]
    return {'recommendation_id': _digest({'baseline_id': context['baseline_id'], 'feed': context['feed'],
                                         'trip_id': trip_id, 'max_shift': limit, 'candidates': candidates}),
            'baseline_id': context['baseline_id'], 'input_sha256': context['input_sha256'],
            'trip_id': trip_id, 'max_shift': limit, 'candidate_count': len(candidates),
            'reference_outings': len(context['inputs']), 'candidates': candidates, 'skipped_candidates': skipped,
            'scope': ('A bounded comparison of the two prepared changes and shifts of one selected trip in '
                      '5-minute steps. Ranked by most improved, then fewest worsened; ties use the scenario ID. '
                      'Unresolved results are reported separately, not counted as benefits. This is not exhaustive '
                      'and does not establish an optimal timetable, passenger benefit or operating feasibility. '
                      'All outing inputs and the stored baseline remain unchanged.')}
