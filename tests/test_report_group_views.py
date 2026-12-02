"""Planner reports keep their source and suppression boundary visible."""

from copy import deepcopy
import html
import re

import pytest

from lwd.web.workflows import group_panel, groups_table


def evidence(source='resident_reports', groups=(), hidden=0, by=('purpose',)):
    return {'source': source, 'groups': {'by': list(by), 'k': 5,
            'groups': list(groups), 'hidden_groups': hidden,
            'shown_checks': sum(row['checks'] for row in groups)}}


def content(markup):
    return ' '.join(html.unescape(re.sub(r'<[^>]*>', ' ', markup)).split())


def row(value, dimension='purpose'):
    return {dimension: value, 'checks': 5, 'works_by_timetable': 2,
            'no_suitable_journey': 2, 'unable_to_determine': 1}


def test_resident_groups_identify_explicit_sharing_without_sample_label():
    data = evidence(groups=[row('hospital')])
    before = deepcopy(data)
    shown = content(groups_table(data))
    assert 'Resident-shared checks' in shown
    assert 'Sample data' not in shown and 'generated' not in shown
    assert 'Only checks explicitly shared with the planner' in shown
    assert 'Private saved outings' in shown and 'not resident counts' in shown
    assert 'Hospital visit' in shown and '1 (20%)' in shown
    assert data == before


def test_empty_shared_collection_is_not_the_sample_collection():
    shown = content(groups_table(evidence()))
    assert 'No shared checks are available for this timetable version yet.' in shown
    assert 'Share with planner' in shown
    assert 'Sample data' not in shown and '120' not in shown


@pytest.mark.parametrize('source,query_source', [('resident_reports', 'reports'), ('sample_checks', 'sample')])
def test_hidden_group_links_keep_the_source_and_reveal_no_group_keys(source, query_source):
    data = evidence(source=source, hidden=2)
    # Unexpected raw fields must never be rendered alongside the approved aggregates.
    data['raw_records'] = [{'user_id': 123, 'origin': 'PRIVATE_ORIGIN'}]
    shown = groups_table(data)
    assert f'/planner/groups?by=area&amp;source={query_source}' in shown
    assert f'/planner/groups?by=purpose&amp;source={query_source}' in shown
    assert 'No groups meet the display threshold' in content(shown)
    assert '0 checks shown' in content(shown) and '2 groups hidden' in content(shown)
    assert 'PRIVATE_ORIGIN' not in shown and 'user_id' not in shown
    assert 'No shared checks are available' not in shown


@pytest.mark.parametrize('value,label', [('other', 'Other'), ('unspecified', 'Prefer not to say'),
                                         ('unassigned', 'Other / unassigned')])
def test_reporting_categories_are_readable(value, label):
    dimension = 'area' if value == 'unassigned' else 'purpose'
    assert label in content(groups_table(evidence(groups=[row(value, dimension)], by=(dimension,))))


def test_unassigned_area_summary_uses_the_same_label_as_the_table():
    shown = content(groups_table(evidence(groups=[row('unassigned', 'area')], by=('area',))))
    assert 'Highest share with no suitable journey: Other / unassigned: 2 of 5 checks' in shown


def test_panel_keeps_source_on_form_and_evidence_download():
    shown = group_panel(evidence(), 'purpose', '/planner#area-patterns')
    assert "name='source'" in shown
    assert "value='reports' selected" in shown
    assert "value='sample'" in shown
    assert "value='purpose' selected" in shown
    assert '/planner/groups?by=purpose&amp;source=reports&amp;export=1' in shown
    assert 'Sample data' not in content(shown)


def test_sample_panel_retains_sample_provenance_and_export_source():
    shown = group_panel(evidence(source='sample_checks'), 'purpose', '/planner/groups', source='sample')
    assert 'Sample data' in content(shown)
    assert "value='sample' selected" in shown
    assert '/planner/groups?by=purpose&amp;source=sample&amp;export=1' in shown


@pytest.mark.parametrize('by,source', [('private_records', 'reports'), ('area', 'other')])
def test_panel_rejects_unsupported_group_or_source(by, source):
    with pytest.raises(ValueError):
        group_panel(evidence(), by, '/planner', source=source)


def test_report_labels_and_panel_action_are_escaped():
    data = evidence(groups=[row('<script>bad()</script>')])
    shown = group_panel(data, 'purpose', "/planner' onmouseover='bad()")
    assert '<script>' not in shown
    assert '&lt;script&gt;bad()&lt;/script&gt;' in shown
    assert "action='/planner&#x27; onmouseover=&#x27;bad()'" in shown


def test_panel_rejects_mismatched_data_source():
    with pytest.raises(ValueError):
        group_panel(evidence(source='sample_checks'), 'purpose', '/planner', source='reports')
