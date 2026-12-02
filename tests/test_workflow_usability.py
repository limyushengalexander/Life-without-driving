"""Planner presentation keeps denominators, unknowns and suppressed evidence honest."""

from copy import deepcopy
import html
import re

import pytest

from lwd.web.workflows import comparison_table, explanation_card, groups_table


def text(markup):
    return " ".join(html.unescape(re.sub(r"<[^>]*>", " ", markup)).split())


def comparison(counts):
    return {"scenario": {"description": "A supplied demonstration change."}, "comparison": {
        "counts": counts, "outings": [{"outing_id": "case-1", "label": "improved",
        "why": "before: no suitable journey; after: works",
        "before": {"reason": "The return bus leaves too early."},
        "after": {"reason": "The added bus gets home before the deadline."}}]}}


def render_comparison(data):
    return comparison_table(data, lambda result, readings: "<p>Journey details</p>", {})


def grouped(groups=(), hidden=0, by=("area",), k=5):
    return {"groups": {"label": "Fictional checks, not residents.", "by": list(by), "k": k,
        "groups": list(groups), "hidden_groups": hidden, "shown_checks": sum(g["checks"] for g in groups)}}


def test_scenario_percentages_include_unresolved_and_preserve_evidence():
    data = comparison({"improved": 2, "worsened": 1, "unchanged": 0, "unresolved": 1})
    original = deepcopy(data)
    shown = render_comparison(data)
    assert 'class="comparison-grid"' in shown
    assert "2 of 4 outings (50%)" in text(shown)
    assert "1 of 4 outings (25%)" in text(shown)
    assert "including unresolved outings" in text(shown)
    assert "Unresolved does not mean unchanged" in text(shown)
    assert "The return bus leaves too early." in text(shown)
    assert "The added bus gets home before the deadline." in text(shown)
    assert data == original


@pytest.mark.parametrize("counts,message", [
    ({"improved": 0, "worsened": 0, "unchanged": 0, "unresolved": 0}, "No outings to compare"),
    ({"improved": 2, "worsened": 1, "unchanged": 0}, "Comparison counts are unavailable"),
])
def test_no_scenario_percentage_when_total_is_empty_or_unknown(counts, message):
    shown = text(render_comparison(comparison(counts)))
    assert message in shown
    assert "%" not in shown


def test_scenario_descriptions_reasons_and_identifiers_are_escaped():
    data = comparison({"improved": 1, "worsened": 0, "unchanged": 0, "unresolved": 0})
    row = data["comparison"]["outings"][0]
    row["outing_id"] = '<img src=x onerror="attack()">'
    row["after"]["reason"] = "<script>attack()</script>"
    data["scenario"]["description"] = "<iframe>unsafe</iframe>"
    shown = render_comparison(data)
    assert "<script>" not in shown and "<img " not in shown and "<iframe>" not in shown
    assert "&lt;script&gt;attack()&lt;/script&gt;" in shown
    assert "&lt;iframe&gt;unsafe&lt;/iframe&gt;" in shown


def test_suppressed_empty_groups_explain_threshold_and_offer_broader_views():
    evidence = grouped(hidden=66, by=("area", "time_band", "purpose"))
    shown = groups_table(evidence)
    content = text(shown)
    assert "No groups meet the display threshold" in content
    assert "66 groups hidden" in content and "0 checks shown" in content
    assert "at least 5 checks" in content
    assert "does not mean that no outings were checked" in content
    assert "/planner/groups?by=area" in shown and "/planner/groups?by=time_band" in shown
    assert "No checks are available" not in content and "%" not in content


def test_no_checks_is_distinct_from_all_groups_hidden():
    content = text(groups_table(grouped()))
    assert "No checks are available for this view" in content
    assert "No groups meet the display threshold" not in content
    assert "%" not in content


def test_area_summary_and_rates_use_only_shown_checks_including_unknown():
    evidence = grouped([
        {"area": "First area", "checks": 6, "works_by_timetable": 3,
         "no_suitable_journey": 2, "unable_to_determine": 1},
        {"area": "Second area", "checks": 10, "works_by_timetable": 8,
         "no_suitable_journey": 2, "unable_to_determine": 0},
    ], hidden=2)
    original = deepcopy(evidence)
    shown = groups_table(evidence)
    content = text(shown)
    assert "Origin area" in content and "Works by the published timetable" in content
    assert "Unable to determine" in content
    assert "3 (50%)" in content and "1 (16.7%)" in content
    assert "Highest share with no suitable journey" in content
    assert "First area: 2 of 6 checks (33.3%)" in content
    assert "16 checks shown" in content and "2 groups hidden" in content
    assert "including unknown results" in content and "shown groups only" in content
    assert "no_suitable_journey" not in content
    assert evidence == original


def test_group_labels_and_unrecognized_values_are_escaped():
    evidence = grouped([{"purpose": "<script>attack()</script>", "checks": 5,
                         "works_by_timetable": 5, "no_suitable_journey": 0, "unable_to_determine": 0}], by=("purpose",))
    evidence["groups"]["label"] = "<img src=x onerror=attack()>"
    shown = groups_table(evidence)
    assert "<script>" not in shown and "<img " not in shown
    assert "&lt;script&gt;attack()&lt;/script&gt;" in shown
    assert "Highest share" not in text(shown)


def test_missing_group_outcome_is_unknown_without_rate_or_ranking():
    evidence = grouped([{"area": "Known area", "checks": 5,
                         "works_by_timetable": 4, "no_suitable_journey": 1}])
    content = text(groups_table(evidence))
    assert "Unknown" in content
    assert "%" not in content and "Highest share" not in content


@pytest.mark.parametrize("source", ["fixed", "ai"])
def test_explanation_collapses_evidence_without_leaking_errors(source):
    answer = {"source": source, "text": "A <script>bad()</script> reply.",
              "uncertain": ["An <img> unknown."], "cited_fields": ["result.reason", "result.<script>"],
              "ai_problem": "PRIVATE_PROVIDER_SECRET", "ai_reply": "DISCARDED_RAW_REPLY"}
    shown = explanation_card(answer)
    assert "<details" in shown and "<summary>Evidence used</summary>" in shown
    assert not re.search(r"<details\b[^>]*\bopen\b", shown)
    assert "result.reason" in shown and "Not known" in text(shown)
    assert "PRIVATE_PROVIDER_SECRET" not in shown and "DISCARDED_RAW_REPLY" not in shown
    assert "<script>" not in shown and "<img>" not in shown
    if source == "fixed":
        assert "calculated result is still available" in text(shown)
        assert "could not provide a verified answer" in text(shown)
    else:
        assert "AI explanation" in text(shown)
        assert "could not provide a verified answer" not in text(shown)
