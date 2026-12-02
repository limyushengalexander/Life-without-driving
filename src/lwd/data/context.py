"""Read dated official aggregates for context, never as inputs to outing calculations.

The bundled facts are authored numeric summaries with source links, not a resident
demand model. Missing values remain None. Missing or malformed files are reported
to the caller; this reader never fetches, creates, or repairs data implicitly.
"""

from __future__ import annotations

from datetime import date
import json
from pathlib import Path
from urllib.parse import urlsplit


DEFAULT_CONTEXT_PATH = Path(__file__).resolve().parents[3] / "data" / "context" / "annaka.json"


def _text(obj: dict, name: str) -> str:
    value = obj.get(name)
    if not isinstance(value, str) or not value.strip():
        raise ValueError(f"Context {name} must be nonempty text.")
    return value


def _url(obj: dict, name: str) -> str:
    value = _text(obj, name)
    parsed = urlsplit(value)
    if parsed.scheme != "https" or not parsed.hostname or parsed.username or parsed.password:
        raise ValueError(f"Context {name} must be an HTTPS source URL without credentials.")
    if any(ord(char) < 32 or char.isspace() for char in value):
        raise ValueError(f"Context {name} must not contain whitespace.")
    return value


def _unique_object(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError(f"Repeated context JSON field: {key}.")
        result[key] = value
    return result


def _invalid_constant(value):
    raise ValueError(f"Invalid context JSON value: {value}.")


def load_context(path: Path | str = DEFAULT_CONTEXT_PATH) -> dict:
    """Return a validated independent dictionary; raise on absent/invalid evidence.

    Each fact has id, label, value (nonnegative integer or None), unit='people',
    year, source_id, source_url, source_title and note. Null is explicitly unknown,
    never zero. Every fact must link to the dataset's source/rights metadata.
    """
    data = json.loads(Path(path).read_text(encoding="utf-8"),
                      object_pairs_hook=_unique_object, parse_constant=_invalid_constant)
    if not isinstance(data, dict):
        raise ValueError("Context must be a JSON object.")
    if data.get("schema_version") != "1" or data.get("scope") != "citywide_context_only":
        raise ValueError("Context must use schema 1 and the citywide_context_only scope.")
    for name in ("title", "geography", "geography_code", "note"):
        _text(data, name)
    checked_on = _text(data, "checked_on")
    try:
        checked = date.fromisoformat(checked_on)
    except ValueError as exc:
        raise ValueError("Context checked_on must be a valid ISO date.") from exc
    if checked.isoformat() != checked_on:
        raise ValueError("Context checked_on must use YYYY-MM-DD.")

    sources = data.get("sources")
    if not isinstance(sources, list) or not sources:
        raise ValueError("Context needs source and attribution records.")
    indexed = {}
    for source in sources:
        if not isinstance(source, dict):
            raise ValueError("Context sources must be objects.")
        for name in ("id", "title", "publisher", "attribution", "licence"):
            _text(source, name)
        _url(source, "url")
        _url(source, "licence_url")
        if source["id"] in indexed:
            raise ValueError("Context source IDs must be unique.")
        indexed[source["id"]] = source

    facts = data.get("facts")
    if not isinstance(facts, list) or not facts:
        raise ValueError("Context facts must be a nonempty list.")
    seen = set()
    for fact in facts:
        if not isinstance(fact, dict):
            raise ValueError("Context facts must be objects.")
        for name in ("id", "label", "source_id", "source_title", "note"):
            _text(fact, name)
        if fact["id"] in seen:
            raise ValueError("Context fact IDs must be unique.")
        seen.add(fact["id"])
        if fact.get("unit") != "people":
            raise ValueError("Context facts are counts of people, not trips or demand estimates.")
        if "value" not in fact:
            raise ValueError("Context fact needs value; use null for an explicitly unknown count.")
        value = fact["value"]
        if value is not None and (isinstance(value, bool) or not isinstance(value, int) or value < 0):
            raise ValueError("Context value must be a nonnegative integer or null.")
        year = fact.get("year")
        if isinstance(year, bool) or not isinstance(year, int) or not 1900 <= year <= checked.year:
            raise ValueError("Context year must identify an observation no later than checked_on.")
        source_url = _url(fact, "source_url")
        source = indexed.get(fact["source_id"])
        if source is None or source["url"] != source_url:
            raise ValueError("Context fact must link to its recorded source URL.")
    return data
