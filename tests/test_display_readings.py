"""Visible labels may gain official readings; calculated evidence and identities must not."""

from copy import deepcopy

from lwd.data.timetable import StopTime, Trip
from lwd.web.planner_actions import trip_choices
from lwd.web.planner_views import options_results
from lwd.web.workflows import comparison_table, explanation_card, groups_table


READINGS = {"安中": "あんなか", "安中駅": "あんなかえき", "病院": "びょういん"}


def test_comparison_title_summary_and_before_after_reasons_all_have_readings_without_mutation():
    evidence = {"scenario": {"title": "Shift 安中駅", "description": "A trip from 安中駅 to 病院."},
                "comparison": {"counts": {"improved": 1, "worsened": 0, "unchanged": 0, "unresolved": 0},
                               "outings": [{"outing_id": "case-安中駅", "label": "improved", "why": "Return to 安中駅 earlier.",
                                            "before": {"reason": "Leave 安中駅 for 病院."},
                                            "after": {"reason": "Leave 安中駅 for 病院 earlier."}}]}}
    original = deepcopy(evidence)
    html = comparison_table(evidence, lambda result, readings: "<p>Nested result</p>", READINGS)
    assert "Shift Annakaeki (安中駅)" in html
    assert "A trip from Annakaeki (安中駅) to Byōin (病院)." in html
    assert "Leave Annakaeki (安中駅) for Byōin (病院)." in html
    assert "Leave Annakaeki (安中駅) for Byōin (病院) earlier." in html
    assert "Return to Annakaeki (安中駅) earlier." in html
    assert "case-安中駅" in html  # exact outing identity
    assert evidence == original


def test_explanation_names_and_unknowns_are_labelled_but_evidence_paths_and_raw_answers_stay_exact():
    answer = {"source": "ai", "text": "Leave 安中駅. Return to Annakaeki (安中駅).",
              "uncertain": ["Walking from 病院 is unknown."], "cited_fields": ["result.安中駅"],
              "ai_reply": "Original provider text", "ai_problem": ""}
    original = deepcopy(answer)
    html = explanation_card(answer, READINGS)
    assert "Leave Annakaeki (安中駅). Return to Annakaeki (安中駅)." in html
    assert "Walking from Byōin (病院) is unknown." in html
    assert "result.安中駅" in html
    assert "Annakaeki (Annakaeki" not in html
    assert answer == original


def test_trip_choices_add_readings_only_to_option_labels(monkeypatch):
    identity = "2平日土曜_安中駅_系統1102"
    trip = Trip(identity, "R", (StopTime(1, "S1", "安中駅", 540, 540), StopTime(2, "S2", "病院", 555, 555)))
    monkeypatch.setattr("lwd.web.planner_actions.load_trips", lambda conn, feed: {identity: trip})
    raw = trip_choices(None, "feed")
    labelled = trip_choices(None, "feed", READINGS)
    assert labelled[0]["trip_id"] == identity == raw[0]["trip_id"]
    assert "Annakaeki (安中駅)" in labelled[0]["label"] and "Byōin (病院)" in labelled[0]["label"]
    assert "Annakaeki" not in raw[0]["label"]


def test_group_labels_use_supplied_readings_without_changing_group_values():
    evidence = {"groups": {"by": ["area"], "k": 5, "label": "Raw source label", "shown_checks": 5,
                           "hidden_groups": 0, "groups": [{"area": "安中", "checks": 5,
                            "works_by_timetable": 3, "no_suitable_journey": 2, "unable_to_determine": 0}]}}
    original = deepcopy(evidence)
    html = groups_table(evidence, READINGS)
    assert html.count("Annaka (安中)") == 2  # leading share and table cell
    assert "<h2>" not in html
    assert "<summary>How to read these groups</summary>" in html
    assert '<details' in html and '<details open' not in html
    assert evidence == original


def test_ranked_titles_and_descriptions_are_display_only():
    evidence = {"scenario": {"title": "Shift 安中駅", "description": "From 安中駅 to 病院."},
                "comparison": {"counts": {"improved": 1, "worsened": 0, "unchanged": 0, "unresolved": 0}}}
    bundle = {"reference_outings": 1, "candidates": [{"rank": 1, "evidence": evidence}],
              "baseline_id": "baseline", "input_sha256": "inputs", "recommendation_id": "ranking"}
    original = deepcopy(bundle)
    html = options_results(bundle, READINGS)
    assert html.count("Shift Annakaeki (安中駅)") == 3
    assert "From Annakaeki (安中駅) to Byōin (病院)." in html
    assert bundle == original
