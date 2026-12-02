"""Version 1 midpoint outing input contract, shared by command and web entry points.

Validation checks structure and values, not transport availability. Unknown stop names,
out-of-feed dates and well-formed unsupported features still reach the journey engine.
Times describe the selected service day in Japan local time; this contract accepts no
overnight outing or time-zone conversion. Validation performs no storage access.
"""

from __future__ import annotations

import re
from copy import deepcopy
from datetime import date

from lwd.engine.reporting import normalize_purpose

CONTRACT_VERSION = "1"
REQUIRED = ("outing_id", "date", "origin", "destinations", "earliest_departure", "return_deadline")
METADATA_FIELDS = frozenset(("about", "expected", "reference", "reference_check", "metadata"))
OUTING_FIELDS = frozenset(REQUIRED) | METADATA_FIELDS | {
    "walk_home_min", "walk_dest_min", "max_transfers", "max_walk_min", "walk_min", "budget_yen", "purpose",
}
DESTINATION_FIELDS = frozenset(("stop", "activity_min", "appointment")) | METADATA_FIELDS


def _text(value, field: str) -> str:
    if not isinstance(value, str) or not value.strip():
        raise ValueError(f"{field} must be a nonempty string.")
    return value.strip()


def _integer(value, field: str, minimum: int = 0, maximum: int | None = None) -> int:
    if isinstance(value, str) and re.fullmatch(r"[0-9]+", value.strip()):
        value = int(value.strip())
    if isinstance(value, bool) or not isinstance(value, int):
        raise ValueError(f"{field} must be a whole number.")
    if value < minimum or (maximum is not None and value > maximum):
        bound = f"{minimum} to {maximum}" if maximum is not None else f"at least {minimum}"
        raise ValueError(f"{field} must be {bound}.")
    return value


def _time(value, field: str) -> str:
    if not isinstance(value, str) or not re.fullmatch(r"(?:[01][0-9]|2[0-3]):[0-5][0-9]", value):
        raise ValueError(f"{field} must use HH:MM from 00:00 to 23:59 (Japan local time).")
    return value


def _known_fields(value: dict, allowed: frozenset, scope: str) -> None:
    unsupported = set(value) - allowed
    if unsupported:
        names = ", ".join(sorted(map(str, unsupported)))
        raise ValueError(f"Unsupported {scope} field(s): {names}. This midpoint version cannot apply those conditions.")


def validate_outing(outing: dict) -> dict:
    """Return an independent normalized copy, or raise ValueError naming an invalid field.

    Durations may be integers or whole-number strings from form fields; booleans,
    fractions and negative durations are rejected. Walking is limited to 240 minutes
    per end and activity to 1440 minutes. Explicit reference/hand-check metadata remains
    intact; unknown fields are rejected rather than silently ignoring an appointment,
    budget or misspelled constraint. Nonzero transfer/legacy walking requests are
    preserved so the engine can explicitly report unsupported_input.
    """
    if not isinstance(outing, dict):
        raise ValueError("outing must be an object.")
    for field in REQUIRED:
        if field not in outing:
            raise ValueError(f"Missing required field: {field}.")
    _known_fields(outing, OUTING_FIELDS, "outing")
    result = deepcopy(outing)
    if 'purpose' in result:
        result['purpose'] = normalize_purpose(result['purpose'])
    for field in ("outing_id", "origin"):
        result[field] = _text(result[field], field)

    value = result["date"]
    if not isinstance(value, str) or not re.fullmatch(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", value):
        raise ValueError("date must use YYYY-MM-DD.")
    try:
        date.fromisoformat(value)
    except ValueError as exc:
        raise ValueError("date must be a valid calendar date in YYYY-MM-DD form.") from exc

    for field in ("earliest_departure", "return_deadline"):
        result[field] = _time(result[field], field)
    if result["return_deadline"] < result["earliest_departure"]:
        raise ValueError("return_deadline must not be earlier than earliest_departure on the same day.")

    destinations = result["destinations"]
    if not isinstance(destinations, list) or len(destinations) != 1 or not isinstance(destinations[0], dict):
        raise ValueError("destinations must contain exactly one destination object.")
    destination = destinations[0]
    _known_fields(destination, DESTINATION_FIELDS, "destination")
    destination["stop"] = _text(destination.get("stop"), "destination stop")
    destination["activity_min"] = _integer(destination.get("activity_min"), "activity_min", 1, 1440)
    if destination.get("appointment") in (None, ""):
        destination.pop("appointment", None)  # optional: without it the activity starts on arrival (D-42)
    else:
        destination["appointment"] = _time(destination["appointment"], "appointment")

    for field in ("walk_home_min", "walk_dest_min"):
        result[field] = _integer(result.get(field, 0), field, 0, 240)
    result["max_transfers"] = _integer(result.get("max_transfers", 0), "max_transfers")
    if result.get("budget_yen") in (None, ""):
        result.pop("budget_yen", None)  # optional: no budget means the fare is shown but not checked (D-43)
    else:
        result["budget_yen"] = _integer(result["budget_yen"], "budget_yen", 0, 1_000_000)
    for field in ("max_walk_min", "walk_min"):
        if field in result:
            result[field] = _integer(result[field], field, 0, 240)
    return result
