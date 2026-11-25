"""R8a–R8c: explain one checked outing in plain language, and answer follow-up questions about it.

Code calculates; the AI only explains (CLAUDE.md). This layer sits beside the engine and never reads timetable
storage: it receives an outing and the engine's result, sends only those (as JSON) to an AI, and checks the reply
against them before showing it. Anything it cannot check, or any failure, gives the fixed sentence instead (R8b):
the result's own reason, which the engine always writes.

The AI is reached through a small client with one method, complete(system, messages) -> {"text", "stop_reason"}.
client_from_env builds one for the MIT Parley API (Anthropic Messages format) from LWD_AI_API_KEY, LWD_AI_BASE_URL
and LWD_AI_MODEL; tests pass a fake. Decision D-45.
"""

from __future__ import annotations

import json
import re
from pathlib import Path
from typing import Mapping, Optional

ENV_KEYS = ("LWD_AI_API_KEY", "LWD_AI_BASE_URL", "LWD_AI_MODEL")

SYSTEM = """You explain the result of a bus-trip check to an older resident of Annaka, Japan, who does not drive.
The check was done by code against the published timetable. You did not calculate it and you must not add to it.

Rules:
- Use only facts in DATA (the outing the person entered and the result). Do not add times, fares, stops, routes,
  bookings or advice that are not in DATA. Do not guess what happens if a bus is late: no delay data exist.
- Say "works by the published timetable", never that the trip is guaranteed.
- If DATA does not answer the question, say so plainly and list what is missing under "uncertain".
- Write {language}, in short, plain sentences, for someone reading on a phone. Times as they appear in DATA.
- Reply with JSON only, no other text:
  {{"answer": "<your explanation>", "cited_fields": ["<dotted paths into DATA you used, e.g. result.outward.depart
  or result.outward.transfers.0.wait_min>"], "uncertain": ["<what DATA does not tell>"]}}"""

LANGUAGES = {"ja": "in Japanese", "en": "in English"}


def _fixed(result: dict, problem: str) -> dict:
    return {"source": "fixed", "text": result.get("reason") or "", "cited_fields": [], "uncertain": [],
            "ai_problem": problem}


def _walk(value, path=""):
    """Every (dotted path, leaf value) in nested dicts and lists."""
    if isinstance(value, dict):
        for k, v in value.items():
            yield from _walk(v, f"{path}.{k}" if path else str(k))
    elif isinstance(value, list):
        for i, v in enumerate(value):
            yield from _walk(v, f"{path}.{i}" if path else str(i))
    else:
        yield path, value


def _has_path(data, path: str) -> bool:
    node = data
    for part in path.split("."):
        if isinstance(node, dict) and part in node:
            node = node[part]
        elif isinstance(node, list) and part.isdigit() and int(part) < len(node):
            node = node[int(part)]
        else:
            return False
    return True


_HHMM = re.compile(r"(?<!\d)(\d{1,2}):(\d{2})(?!\d)")
_JA_TIME = re.compile(r"(?<!\d)(\d{1,2})時(?:(\d{1,2})分|(半))?")
_YEN = re.compile(r"[¥￥]\s?(\d[\d,]*)|(\d[\d,]*)\s?円")
_MINUTES = re.compile(r"(?<![\d:])(\d+)\s?(?:分|min(?:ute)?s?\b)")


def _facts_in_data(data) -> tuple[set, set, set]:
    times, numbers, texts = set(), set(), []
    for _, v in _walk(data):
        if isinstance(v, bool):
            continue
        if isinstance(v, int):
            numbers.add(v)
        elif isinstance(v, float) and v.is_integer():
            numbers.add(int(v))
        elif isinstance(v, str):
            texts.append(v)
            times |= {f"{int(h):02d}:{m}" for h, m in _HHMM.findall(v)}
    return times, numbers, set(texts)


def _facts_in_words(words: list[str]) -> tuple[set, set, set]:
    """Times, numbers and text the person wrote themselves (their questions): they may be repeated back."""
    times, numbers = set(), set()
    for w in words:
        for m in _JA_TIME.finditer(w):
            times.add(f"{int(m.group(1)):02d}:" + ("30" if m.group(3) else f"{int(m.group(2) or 0):02d}"))
        times |= {f"{int(h):02d}:{mm}" for h, mm in _HHMM.findall(w)}
        numbers |= {int(n.replace(",", "")) for n in re.findall(r"\d[\d,]*", w)}
    return times, numbers, set(words)


def check_answer(text: str, cited: list, data: dict, known_stops=(), asked=()) -> Optional[str]:
    """None if every checkable fact in the answer is in DATA or in the person's own questions (asked),
    otherwise what is wrong."""
    times, numbers, texts = _facts_in_data(data)
    q_times, q_numbers, q_texts = _facts_in_words(list(asked))
    times, numbers, texts = times | q_times, numbers | q_numbers, texts | q_texts
    for path in cited:
        if not isinstance(path, str) or not path.startswith(("outing.", "result.")) or not _has_path(data, path):
            return f"cited field not in the data: {path}"
    rest = text
    for m in list(_JA_TIME.finditer(text)):
        minute = "30" if m.group(3) else f"{int(m.group(2) or 0):02d}"
        t = f"{int(m.group(1)):02d}:{minute}"
        if t not in times:
            return f"time not in the data: {t}"
        rest = rest.replace(m.group(0), " ")
    for h, mm in _HHMM.findall(rest):
        t = f"{int(h):02d}:{mm}"
        if t not in times:
            return f"time not in the data: {t}"
    rest = _HHMM.sub(" ", rest)
    for a, b in _YEN.findall(rest):
        yen = int((a or b).replace(",", ""))
        if yen not in numbers:
            return f"yen amount not in the data: {yen}"
    rest = _YEN.sub(" ", rest)
    for m in _MINUTES.findall(rest):
        if int(m) not in numbers:
            return f"minutes not in the data: {m}"
    joined = "\n".join(texts)
    for stop in sorted(known_stops, key=len, reverse=True):
        if stop and stop in text and stop not in joined:
            return f"stop not in the data: {stop}"
    return None


def _parse(text: str) -> Optional[dict]:
    t = text.strip()
    fence = re.match(r"^```(?:json)?\s*(.*?)\s*```$", t, re.S)
    if fence:
        t = fence.group(1)
    try:
        reply = json.loads(t)
    except json.JSONDecodeError:
        return None
    if not isinstance(reply, dict) or not isinstance(reply.get("answer"), str):
        return None
    cited, uncertain = reply.get("cited_fields", []), reply.get("uncertain", [])
    if not isinstance(cited, list) or not isinstance(uncertain, list):
        return None
    return {"answer": reply["answer"], "cited_fields": cited, "uncertain": [str(u) for u in uncertain]}


def explain(outing: dict, result: dict, ai, *, question: Optional[str] = None, history: Optional[list] = None,
            lang: str = "ja", known_stops=()) -> dict:
    """Explain the result (R8a) or answer a follow-up question (R8c); the fixed sentence when that fails (R8b).

    Returns {"source": "ai" | "fixed", "text", "cited_fields", "uncertain", "ai_problem"}.
    known_stops: every stop name in the timetable, so an answer naming a stop that is not in DATA is caught.
    """
    if ai is None:
        return _fixed(result, "no AI configured")
    data = {"outing": outing, "result": result}
    system = SYSTEM.format(language=LANGUAGES.get(lang, LANGUAGES["ja"]))
    opening = "DATA:\n" + json.dumps(data, ensure_ascii=False, sort_keys=True)
    if question is None:
        messages = [{"role": "user", "content": opening + "\n\nExplain this result to the person."}]
    else:
        messages = [{"role": "user", "content": opening}, *(history or []), {"role": "user", "content": question}]
    try:
        reply = ai.complete(system, messages)
    except Exception as exc:  # any failure of the AI service: the result still shows (R8b)
        return _fixed(result, f"AI error: {type(exc).__name__}: {exc}")
    if reply.get("stop_reason") == "refusal":
        return _fixed(result, "AI refused to answer")
    parsed = _parse(reply.get("text") or "")
    if parsed is None:
        return _fixed(result, "AI reply was not the expected JSON")
    asked = [m["content"] for m in (history or []) if m.get("role") == "user" and isinstance(m.get("content"), str)]
    asked += [question] if question else []
    problem = check_answer(parsed["answer"], parsed["cited_fields"], data, known_stops, asked)
    if problem:
        return _fixed(result, f"AI answer discarded: {problem}")
    return {"source": "ai", "text": parsed["answer"], "cited_fields": parsed["cited_fields"],
            "uncertain": parsed["uncertain"], "ai_problem": ""}


class AnthropicFormatClient:
    """The MIT Parley API (or any Anthropic Messages endpoint) through the official SDK, Bearer authentication."""

    def __init__(self, api_key: str, base_url: str, model: str, effort: str = "low", timeout: float = 60.0):
        import anthropic  # optional dependency: uv sync --extra ai

        self.model, self.effort = model, effort
        self._client = anthropic.Anthropic(auth_token=api_key, base_url=base_url, timeout=timeout, max_retries=1)

    def complete(self, system: str, messages: list) -> dict:
        response = self._client.messages.create(
            model=self.model, max_tokens=4000, system=system, messages=messages,
            output_config={"effort": self.effort},
        )
        text = "".join(b.text for b in response.content if b.type == "text")
        return {"text": text, "stop_reason": response.stop_reason}


def read_env_file(path: Path | str) -> dict:
    """The LWD_AI_* settings from a .env file (KEY=value lines); a missing file gives {}. Never printed."""
    p = Path(path)
    if not p.is_file():
        return {}
    settings = {}
    for line in p.read_text(encoding="utf-8").splitlines():
        key, sep, value = line.strip().partition("=")
        if sep and key in ENV_KEYS and value.strip():
            settings[key] = value.strip().strip('"').strip("'")
    return settings


def client_from_env(env: Mapping[str, str]):
    """(client, "") when LWD_AI_API_KEY, LWD_AI_BASE_URL and LWD_AI_MODEL are set and the SDK is installed;
    otherwise (None, why)."""
    missing = [k for k in ENV_KEYS if not env.get(k)]
    if missing:
        return None, f"not set: {', '.join(missing)}"
    try:
        client = AnthropicFormatClient(env["LWD_AI_API_KEY"], env["LWD_AI_BASE_URL"], env["LWD_AI_MODEL"])
    except ImportError:
        return None, "the anthropic package is not installed (uv sync --extra ai)"
    return client, ""
