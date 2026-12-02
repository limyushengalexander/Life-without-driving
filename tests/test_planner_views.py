"""Planner controls preserve choices and keep public context separate from model results."""

from html.parser import HTMLParser

from lwd.web import planner_views


class Elements(HTMLParser):
    def __init__(self, markup):
        super().__init__()
        self.nodes = []
        self.feed(markup)

    def handle_starttag(self, tag, attrs):
        self.nodes.append((tag, dict(attrs)))

    def all(self, tag):
        return [attrs for name, attrs in self.nodes if name == tag]


def test_public_context_retains_zero_marks_missing_unknown_and_escapes_sources():
    context = {"title": "Annaka context", "geography": "Annaka City, Gunma, Japan", "geography_code": "10211",
               "checked_on": "2026-12-02", "note": "Census counts, not app users.",
               "facts": [
                   {"id": "population", "label": "Population", "value": 54321, "unit": "people", "year": 2020,
                    "source_url": "https://example.jp/census?a=1&b=2", "source_title": "Official census", "note": "Resident population."},
                   {"id": "zero", "label": "Recorded zero", "value": 0, "unit": "people", "year": 2020},
                   {"id": "unknown", "label": "Missing", "value": None, "unit": "people", "year": 2020},
                   {"id": "invalid", "label": '<script>alert(1)</script>', "value": float("nan"), "unit": "people", "year": None,
                    "source_url": "javascript:alert(1)", "source_title": "Bad source"}],
               "sources": [{"id": "source", "title": "Source details", "url": "https://example.jp/source",
                            "publisher": "Official publisher", "attribution": "Credit", "licence": "Public terms",
                            "licence_url": "javascript:alert(2)"}]}
    markup = planner_views.context_card(context)
    assert "54,321" in markup and "<strong>0</strong>" in markup
    assert markup.count("<strong>Unknown</strong>") == 2
    assert "2020" in markup and "people" in markup
    assert "separate from sample outing checks" in markup
    assert "<script>" not in markup and "javascript:" not in markup
    links = Elements(markup).all("a")
    assert {link["href"] for link in links} == {"https://example.jp/census?a=1&b=2", "https://example.jp/source"}
    assert all(set(link["rel"].split()) >= {"noopener", "noreferrer"} for link in links)


def test_custom_form_keeps_trusted_fields_and_all_selections_without_unescaped_input():
    fields = '<input type="hidden" name="csrf" value="known-token"><input type="hidden" name="baseline_id" value="base">'
    unsafe = '<trip "id">'
    markup = planner_views.custom_form(fields, [{"trip_id": unsafe, "label": '<Bus & "route">'}],
                                      {"trip_id": unsafe, "operation": "shift_trip", "minutes": "-15", "day": "saturday",
                                       "question": '<script>alert("question")</script>', "lang": "ja"})
    elements = Elements(markup)
    form, = elements.all("form")
    assert form["method"].lower() == "post" and form["action"] == "/planner/scenarios"
    assert fields in markup
    inputs = {node.get("name"): node for node in elements.all("input")}
    assert inputs["scenario"]["value"] == "custom"
    assert inputs["minutes"]["value"] == "-15"
    assert inputs["minutes"]["min"] == "-60" and inputs["minutes"]["max"] == "60"
    selected = {node["value"] for node in elements.all("option") if "selected" in node}
    assert selected >= {unsafe, "shift_trip", "saturday", "ja"}
    assert {node["value"] for node in elements.all("button")} == {"compare", "explain", "export"}
    assert "<script>" not in markup and '<Bus & "route">' not in markup
    assert inputs["question"]["value"] == '<script>alert("question")</script>'
    limitation = "only on selected days with existing service and within timetable validity"
    assert limitation in markup
    assert "does not create service on a no-service holiday or a date outside the feed" in markup
    assert markup.index(limitation) < markup.index('<button name="action"')


def test_options_form_constrains_search_range_and_retains_question_language():
    markup = planner_views.options_form("<input name='csrf' value='token'>", [{"trip_id": "trip-a", "label": "Trip A"}],
                                       {"trip_id": "trip-a", "max_shift": "20", "lang": "ja", "question": "Why this option?"})
    elements = Elements(markup)
    form, = elements.all("form")
    assert form["action"] == "/planner/options" and form["method"].lower() == "post"
    options = elements.all("option")
    assert {option["value"] for option in options if option["value"].isdigit()} == {str(value) for value in range(0, 31, 5)}
    assert {option["value"] for option in options if "selected" in option} >= {"trip-a", "20", "ja"}
    assert {button["value"] for button in elements.all("button")} == {"search", "explain", "export"}
    assert "Why this option?" in markup
    assert '>Explain highest-ranked option</button>' in markup


def bundle(counts):
    return {"baseline_id": "base", "input_sha256": "input", "recommendation_id": "ranking", "trip_id": "trip-a",
            "max_shift": 15, "candidate_count": len(counts), "reference_outings": 16,
            "scope": "One trip, only the listed alternatives.", "skipped_candidates": [],
            "candidates": [{"rank": i + 1, "evidence": {"scenario": {"scenario_id": f"c{i}", "title": f"Option {i + 1}",
                                                                 "description": "A published trip is shifted.", "changes": []},
                                                      "comparison": {"counts": count, "outings": []}}}
                           for i, count in enumerate(counts)]}


def test_options_results_show_every_candidate_all_counts_and_limited_ranking_scope():
    result = bundle([{"improved": 3, "worsened": 1, "unchanged": 11, "unresolved": 1},
                     {"improved": 0, "worsened": 2, "unchanged": 13, "unresolved": 1}])
    result["candidates"][1]["evidence"]["scenario"]["title"] = '<script>alert("title")</script>'
    markup = planner_views.options_results(result)
    assert len(Elements(markup).all("tr")) == 3
    assert "Improved" in markup and "Worsened" in markup and "Unchanged" in markup and "Unresolved" in markup
    assert "best among the tested options" in markup
    assert "not a global optimum" in markup
    assert "outings, not residents" in markup
    assert "same outing inputs" in markup
    assert 'class="worsened"' in markup
    assert "<script>" not in markup
    assert "1 worsened" in markup  # top option's harm remains visible


def test_zero_improvement_does_not_claim_a_recommended_improvement_and_unknown_stays_unknown():
    result = bundle([{"improved": 0, "worsened": 0, "unchanged": 15, "unresolved": 1},
                     {"improved": 0, "worsened": None, "unchanged": 15, "unresolved": 1}])
    markup = planner_views.options_results(result)
    assert "No tested option improves an outing" in markup
    assert "Unknown" in markup
    assert "Unresolved does not mean unchanged" in markup


def test_empty_options_results_explain_no_candidates_without_fabricated_best_choice():
    result = bundle([])
    result["skipped_candidates"] = [{"reason": '<script>alert("skipped")</script>'}]
    markup = planner_views.options_results(result)
    assert "No valid candidate comparisons are available" in markup
    assert "best among" not in markup
    assert "<script>" not in markup
