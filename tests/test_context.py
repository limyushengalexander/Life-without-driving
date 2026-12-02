"""Official city context stays sourced, dated and separate from example outings."""

from copy import deepcopy
import json

import pytest

from lwd.data.context import DEFAULT_CONTEXT_PATH, load_context


def write_context(tmp_path, value):
    path = tmp_path / "context.json"
    path.write_text(json.dumps(value, ensure_ascii=False), encoding="utf-8")
    return path


def test_bundled_context_has_four_dated_citywide_facts_and_citations():
    data = load_context()
    assert data["schema_version"] == "1"
    assert data["geography_code"] == "10211"
    assert data["scope"] == "citywide_context_only"
    facts = {fact["id"]: fact for fact in data["facts"]}
    assert set(facts) == {"population", "aged_65_plus", "outbound_work_study", "inbound_work_study"}
    assert all(fact["year"] == 2020 and fact["unit"] == "people" for fact in facts.values())
    assert facts["population"]["value"] == 54907
    assert facts["aged_65_plus"]["value"] == 19753
    assert facts["outbound_work_study"]["value"] == 12047
    assert facts["inbound_work_study"]["value"] == 8831
    assert all(fact["source_url"].startswith("https://www.city.annaka.lg.jp/") for fact in facts.values())
    assert all(fact["source_title"] and fact["note"] for fact in facts.values())
    assert "not bus ridership" in data["note"]
    assert "do not estimate" in data["note"]
    assert all(source["attribution"] and source["licence_url"] for source in data["sources"])


def test_unknown_is_retained_and_missing_file_is_not_created(tmp_path):
    data = load_context()
    data["facts"][0]["value"] = None
    data["facts"][0]["note"] = "The population value is not available in this source."
    loaded = load_context(write_context(tmp_path, data))
    assert loaded["facts"][0]["value"] is None
    missing = tmp_path / "missing.json"
    with pytest.raises(FileNotFoundError):
        load_context(missing)
    assert not missing.exists()


@pytest.mark.parametrize("field,value", [
    ("value", True), ("value", -1), ("value", 1.5), ("value", "54907"),
    ("unit", "passengers per day"), ("year", True), ("year", 2030),
    ("source_url", "javascript:alert(1)"), ("source_title", ""),
])
def test_invalid_fact_cannot_be_shown_as_verified_context(tmp_path, field, value):
    data = load_context()
    data["facts"][0][field] = value
    with pytest.raises(ValueError):
        load_context(write_context(tmp_path, data))


def test_missing_value_duplicate_ids_and_unlinked_sources_are_rejected(tmp_path):
    original = load_context()
    missing = deepcopy(original)
    del missing["facts"][0]["value"]
    duplicate = deepcopy(original)
    duplicate["facts"][1]["id"] = duplicate["facts"][0]["id"]
    unlinked = deepcopy(original)
    unlinked["facts"][0]["source_id"] = "not-a-source"
    changed_scope = deepcopy(original)
    changed_scope["scope"] = "estimated_bus_demand"
    for data in (missing, duplicate, unlinked, changed_scope):
        with pytest.raises(ValueError):
            load_context(write_context(tmp_path, data))


def test_unknown_needs_explanation_and_reads_are_independent(tmp_path):
    first = load_context()
    first["facts"][0]["value"] = None
    first["facts"][0]["note"] = ""
    with pytest.raises(ValueError):
        load_context(write_context(tmp_path, first))
    first["title"] = "changed by caller"
    assert load_context(DEFAULT_CONTEXT_PATH)["title"] != first["title"]


@pytest.mark.parametrize("raw", ['{"schema_version":"1","schema_version":"2"}', '{"value":NaN}', '[]'])
def test_ambiguous_or_non_object_json_is_rejected(tmp_path, raw):
    path = tmp_path / "invalid.json"
    path.write_text(raw, encoding="utf-8")
    with pytest.raises(ValueError):
        load_context(path)
