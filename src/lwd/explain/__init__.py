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

from lwd.engine.inputs import METADATA_FIELDS

ENV_KEYS = ("LWD_AI_API_KEY", "LWD_AI_BASE_URL", "LWD_AI_MODEL")


def input_only(outing: dict) -> dict:
    """The outing as the person entered it: without expected answers, hand-check notes or other metadata, which
    the AI must never see (they would give it the answer)."""
    clean = {k: v for k, v in outing.items() if k not in METADATA_FIELDS}
    if isinstance(clean.get("destinations"), list):
        clean["destinations"] = [{k: v for k, v in d.items() if k not in METADATA_FIELDS} if isinstance(d, dict) else d
                                 for d in clean["destinations"]]
    return clean

SYSTEM = """You explain the result of a bus-trip check to an older resident of Annaka, Japan, who does not drive.
The check was done by code against the published timetable. You did not calculate it and you must not add to it.

Rules:
- Use only facts in DATA (the outing the person entered and the result). Do not add times, fares, stops, routes,
  bookings or advice that are not in DATA. Do not guess what happens if a bus is late: no delay data exist.
- Use supplied counts directly. Do not derive new counts, totals, percentages or rates, or compare derived
  shares, even qualitatively as "similar" or "higher".
- Do not call a bus the "only", "last" or unique option unless a structured DATA field explicitly establishes
  that property. A shown journey or a failed search does not establish it.
- Say "works by the published timetable", never that the trip is guaranteed.
- Focus on the requested explanation or question; omit unrelated comparisons and background.
- If DATA does not answer the question, say so plainly. Under "uncertain", list only missing facts relevant to
  the requested explanation or question, not generic unrelated caveats.
- If asked about taxis and DATA has no taxi information, describe the limitation as "Taxi information is not
  included in this version yet" (translated into the requested language). Do not promise future coverage or
  invent taxi availability, fares or journey times.
- Uncertainty must not contradict the supplied result or deny information already in DATA. A supplied backup
  is a timetable option; distinguish it from unknown real-world delays. Preserve the scope of the stated
  reason: no_service_on_date means no service in the checked feed on that date, regardless of transfer limits.
- Do not infer a service problem or recommend checking a journey merely from an internal identifier.
- Fare comparisons concern the supplied adult cash and pass options only; do not claim a globally cheapest
  fare when eligibility or reduced fares are unknown.
- Each cited_fields entry must be a complete, existing path from the DATA root, starting with outing. or
  result. Never omit the root prefix, even for nested destination fields. Check every path before replying.
- Write {language}, in short, plain sentences, for someone reading on a phone. Times as they appear in DATA.
- Reply with JSON only, no other text:
  {{"answer": "<your explanation>", "cited_fields": ["<dotted paths into DATA you used, e.g. result.outward.depart
  or result.outward.transfers.0.wait_min>"], "uncertain": ["<what DATA does not tell>"]}}"""

LANGUAGES = {"ja": "in Japanese", "en": "in English"}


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
_JA_TIME = re.compile(r"(?<!\d)(\d{1,2})時(?!間)(?:(\d{1,2})分|(半))?")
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
            numbers |= {int((a or b).replace(",", "")) for a, b in _YEN.findall(v)}  # e.g. "budget of ¥400"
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


def check_answer(text: str, cited: list, data: dict, known_stops=(), asked=(),
                 prefixes=("outing.", "result.")) -> Optional[str]:
    """None if every checkable fact in the answer is in DATA or in the person's own questions (asked),
    otherwise what is wrong."""
    times, numbers, texts = _facts_in_data(data)
    q_times, q_numbers, q_texts = _facts_in_words(list(asked))
    times, numbers, texts = times | q_times, numbers | q_numbers, texts | q_texts
    for path in cited:
        if not isinstance(path, str) or not path.startswith(prefixes) or not _has_path(data, path):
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


def _ask(ai, system: str, data: dict, task: str, question, history, fixed_text: str, check, *,
         lang: str = "ja", fixed_citations=()) -> dict:
    """Send DATA (and any question) to the AI, parse its JSON reply and check it; the fixed text on any failure."""
    def fixed(problem, ai_reply=""):
        text, uncertain = fixed_text, []
        if question and question.strip():
            notice = ("この質問には、根拠を確認できた回答を返せませんでした。" if lang == "ja" else
                      "I could not provide a verified answer to your question.")
            text = notice + "\n\n" + fixed_text
            uncertain = [("質問への回答は確認できていません。以下は既存の計算結果だけです。" if lang == "ja" else
                          "The requested answer is unverified; the summary covers only the existing calculation.")]
        cited = [path for path in fixed_citations if _has_path(data, path)]
        return {"source": "fixed", "text": text, "cited_fields": cited, "uncertain": uncertain, "ai_problem": problem,
                "ai_reply": ai_reply}

    if ai is None:
        return fixed("no AI configured")
    opening = "DATA:\n" + json.dumps(data, ensure_ascii=False, sort_keys=True)
    if question is None:
        messages = [{"role": "user", "content": opening + "\n\n" + task}]
    else:
        messages = [{"role": "user", "content": opening}, *(history or []), {"role": "user", "content": question}]
    try:
        reply = ai.complete(system, messages)
    except Exception as exc:  # any failure of the AI service: the result still shows (R8b)
        return fixed(f"AI error: {type(exc).__name__}: {exc}")
    if reply.get("stop_reason") == "refusal":
        return fixed("AI refused to answer")
    parsed = _parse(reply.get("text") or "")
    if parsed is None:
        return fixed("AI reply was not the expected JSON", reply.get("text") or "")
    asked = [m["content"] for m in (history or []) if m.get("role") == "user" and isinstance(m.get("content"), str)]
    asked += [question] if question else []
    problem = check(parsed, asked)
    if problem:
        return fixed(f"AI answer discarded: {problem}", parsed["answer"])
    return {"source": "ai", "text": parsed["answer"], "cited_fields": parsed["cited_fields"],
            "uncertain": parsed["uncertain"], "ai_problem": "", "ai_reply": parsed["answer"]}


def explain(outing: dict, result: dict, ai, *, question: Optional[str] = None, history: Optional[list] = None,
            lang: str = "ja", known_stops=()) -> dict:
    """Explain the result (R8a) or answer a follow-up question (R8c); the fixed sentence when that fails (R8b).

    Returns {"source": "ai" | "fixed", "text", "cited_fields", "uncertain", "ai_problem", "ai_reply"}; ai_reply is
    what the AI said, kept even when it was discarded (for the evaluation), never shown to the person instead.
    known_stops: every stop name in the timetable, so an answer naming a stop that is not in DATA is caught.
    """
    data = {"outing": input_only(outing), "result": result}
    system = SYSTEM.format(language=LANGUAGES.get(lang, LANGUAGES["ja"]))
    return _ask(ai, system, data, "Explain this result to the person.", question, history,
                result.get("reason") or "",
                lambda p, asked: check_answer(p["answer"], p["cited_fields"], data, known_stops, asked),
                lang=lang, fixed_citations=("result.reason",))


# --- P1 (Tier 2): the planner AI explains a scenario comparison ------------------------------------------

PLANNER_SYSTEM = """You explain to a transport planner in Annaka, Japan, what one timetable change (a scenario) does
to a set of reference outings. Code applied the change to the published timetable and checked every outing before
and after it; you did not calculate anything and you must not add to it.

Rules:
- Use only facts in DATA (the comparison: the scenario, the counts per label and each outing's results before and
  after). Do not add times, fares, stops, routes, numbers of passengers or residents, costs, or recommendations
  that are not in DATA. The outings are a small synthetic reference set, not a survey of residents.
- In routine explanations, call these "reference outings" (translated as needed). Keep clear that counts
  describe outing checks, not residents, passengers or measured demand. Do not add class-project, demonstration
  or prototype framing. If asked about the data's origin or realism, explain that the outings are prepared
  example cases, not observed residents' trips; the timetable used to check them is published data.
- Use supplied counts directly. Do not derive new counts, totals, percentages or rates, or compare derived
  shares, even qualitatively as "similar" or "higher".
- Do not call a bus the "only", "last" or unique option unless a structured DATA field explicitly establishes
  that property. A shown journey or a failed search does not establish it.
- Labels: improved, worsened, unchanged, unresolved (cannot be determined before or after; never treat it as
  "no effect"). Name the outings by their outing_id.
- Say "by the published timetable"; a result is not a guarantee.
- Focus on the requested explanation or question; omit unrelated comparisons and background.
- If DATA does not answer the question, say so plainly. Under "uncertain", list only missing facts relevant to
  the requested explanation or question, not generic unrelated caveats.
- Uncertainty must not contradict the supplied results or deny information already in DATA. A supplied backup
  is a timetable option, not evidence about real-world delays. Preserve the scope of each stated reason;
  do not infer a service problem from an internal identifier.
- Before saying a fact is missing, check both structured fields and supplied reason text. When information is
  absent for one outing, name that outing and the specific missing fact; do not generalize this to all outings.
  A missing dedicated field does not mean the fact is absent from a supplied reason.
  Keep uncertainty about an outing's date specific to that outing, without denying dates supplied for others.
  Use those supplied facts as given; do not infer missing dates from scenario titles or internal identifiers.
- Each cited_fields entry must be a complete, existing path from the DATA root, starting with comparison.
  Never omit that prefix. Check every path before replying.
- Write {language}, briefly, for a planner.
- Reply with JSON only, no other text:
  {{"answer": "<your explanation>", "cited_fields": ["<dotted paths into DATA you used, e.g.
  comparison.counts.worsened or comparison.outings.0.label>"], "uncertain": ["<what DATA does not tell>"]}}"""

_COUNT = re.compile(r"(?<![\d:-])(\d+)\s?(?:件|つの外出|(?:outings?|cases?)\b)")
_OUTING_ID = re.compile(r"(?<![A-Za-z0-9])([a-z]{2}-\d{3})(?!\d)")
_LABELS_JA = {"improved": "改善", "worsened": "悪化", "unchanged": "変化なし", "unresolved": "判断できない"}


def comparison_summary(comparison: dict, lang: str = "en") -> str:
    """The fixed summary of a comparison, written by code: the counts and the outings for each label."""
    parts = []
    for label, n in comparison["counts"].items():
        ids = [r["outing_id"] for r in comparison["outings"] if r["label"] == label]
        listed = f" ({', '.join(ids)})" if ids and label != "unchanged" else ""
        parts.append(f"{_LABELS_JA[label]} {n}件{listed}" if lang == "ja" else f"{label} {n}{listed}")
    if lang == "ja":
        return f"シナリオ「{comparison['title']}」：" + "、".join(parts) + "（公表の時刻表での判定）。"
    return f"Scenario '{comparison['title']}': " + ", ".join(parts) + " (by the published timetable)."


def _check_planner(text, cited, data, known_stops, asked, prefixes, ids, counts, what) -> Optional[str]:
    problem = check_answer(text, cited, data, known_stops, asked, prefixes=prefixes)
    if problem:
        return problem
    for outing_id in _OUTING_ID.findall(text):
        if outing_id not in ids:
            return f"outing not in the {what}: {outing_id}"
    counts = set(counts) | _facts_in_words(list(asked))[1]
    for n in _COUNT.findall(text):
        if int(n) not in counts:
            return f"count of outings not in the {what}: {n}"
    return None


def check_comparison_answer(text: str, cited: list, data: dict, known_stops=(), asked=()) -> Optional[str]:
    """As check_answer, plus: every count of outings and every outing id in the answer must be in the comparison."""
    comparison = data["comparison"]
    return _check_planner(text, cited, data, known_stops, asked, ("comparison.",),
                          {r["outing_id"] for r in comparison["outings"]},
                          set(comparison["counts"].values()) | {len(comparison["outings"])}, "comparison")


def explain_comparison(comparison: dict, ai, *, question: Optional[str] = None, history: Optional[list] = None,
                       lang: str = "ja", known_stops=()) -> dict:
    """Explain a scenario comparison to the planner (P1), or answer a follow-up question about it.

    comparison: the output of lwd.engine.scenarios.compare. Same return shape as explain(); the fixed text is
    comparison_summary().
    """
    data = {"comparison": comparison}
    system = PLANNER_SYSTEM.format(language=LANGUAGES.get(lang, LANGUAGES["ja"]))
    return _ask(ai, system, data, "Explain what this timetable change does to the reference outings.", question,
                history, comparison_summary(comparison, lang),
                lambda p, asked: check_comparison_answer(p["answer"], p["cited_fields"], data, known_stops, asked),
                lang=lang, fixed_citations=("comparison.title", "comparison.counts", "comparison.outings"))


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


# --- P2 (Tier 3): the planner asks the AI about the baseline (R8c on the baseline) ---------------------------

BASELINE_SYSTEM = """You answer a transport planner's questions about the baseline in Annaka, Japan: a small set of
reference outings, each checked by code against the published timetable, and possibly grouped outing checks.
You did not calculate anything and you must not add to it.

Rules:
- Use only facts in DATA (the baseline: its counts per status and each outing with its result; and, if present,
  the grouped counts). Do not add times, fares, stops, routes, numbers of passengers or residents, costs, or
  recommendations that are not in DATA. The reference outings are prepared examples.
- Respect the grouped source: groups.source = resident_reports means checks explicitly shared through the
  resident form. Call them "resident-shared checks". They are planned checks, not verified trips taken,
  passenger counts or measured demand. Otherwise the grouped collection contains generated "sample checks".
  Never merge these sources or claim private saved outings were shared. A purpose is resident-selected for
  shared checks, and generated for sample checks; it does not come from the published timetable.
- In routine explanations, use "reference outings" and the correct grouped source label above (translated
  as needed). Counts describe checks, not residents or passengers. Do not add class-project, demonstration
  or prototype framing. If asked about origin, explain the supplied source accurately; the timetable is
  published data. Hidden groups provide no individual records, sizes, purposes or outcomes to infer.
- Use supplied counts directly. Do not derive new counts, totals, percentages or rates, or compare derived
  shares, even qualitatively as "similar" or "higher".
- Do not call a bus the "only", "last" or unique option unless a structured DATA field explicitly establishes
  that property. A shown journey or a failed search does not establish it.
- Statuses: works_by_timetable, no_suitable_journey, unable_to_determine (cannot be determined; never "no buses").
  Name outings by their outing_id.
- Say "by the published timetable"; a result is not a guarantee.
- Focus on the requested explanation or question; omit unrelated comparisons and background.
- If DATA does not answer the question, say so plainly. Under "uncertain", list only missing facts relevant to
  the requested explanation or question, not generic unrelated caveats.
- Uncertainty must not contradict the supplied results or deny information already in DATA. Preserve the scope
  of each stated reason; do not infer a service problem from an internal identifier.
- Keep grouped checks separate from reference outings. Do not use a reference outing's reason to explain a
  group's count; grouped counts alone do not give reasons for those checks.
- Each cited_fields entry must be a complete, existing path from the DATA root, starting with baseline. or
  groups. Never omit the root prefix. Check every path before replying.
- Write {language}, briefly, for a planner.
- Reply with JSON only, no other text:
  {{"answer": "<your answer>", "cited_fields": ["<dotted paths into DATA you used, e.g.
  baseline.counts.no_suitable_journey or baseline.outings.1.result.reason_code>"], "uncertain": ["<what DATA does
  not tell>"]}}"""

_STATUSES = ("works_by_timetable", "no_suitable_journey", "unable_to_determine")
_STATUS_WORDS = {"works_by_timetable": ("works by the timetable", "時刻表で行ける"),
                 "no_suitable_journey": ("no suitable journey", "行けない"),
                 "unable_to_determine": ("unable to determine", "判断できない")}


def baseline_data(snapshot: dict) -> dict:
    """What the AI is given about a stored baseline (lwd.data.baseline snapshot): its id, feed, the counts per
    status and each outing with its result."""
    outings = [{"outing_id": r["outing"]["outing_id"], "outing": input_only(r["outing"]), "result": r["result"]}
               for r in snapshot["rows"]]
    return {"baseline_id": snapshot.get("baseline_id"), "created_at": snapshot.get("created_at"),
            "feed": snapshot.get("feed"),
            "counts": {s: sum(o["result"]["status"] == s for o in outings) for s in _STATUSES},
            "outings": outings}


def baseline_summary(base: dict, lang: str = "en") -> str:
    parts = []
    for s in _STATUSES:
        ids = [o["outing_id"] for o in base["outings"] if o["result"]["status"] == s]
        listed = f" ({', '.join(ids)})" if ids and s != "works_by_timetable" else ""
        word = _STATUS_WORDS[s][1 if lang == "ja" else 0]
        parts.append(f"{word} {base['counts'][s]}件{listed}" if lang == "ja" else f"{word} {base['counts'][s]}{listed}")
    if lang == "ja":
        return f"AI では答えられませんでした。基準 {base['baseline_id']} の参照の外出 {len(base['outings'])}件：" + "、".join(parts) + "。"
    return (f"The AI could not answer. Baseline {base['baseline_id']}, {len(base['outings'])} reference outings: "
            + ", ".join(parts) + ".")


def explain_baseline(snapshot: dict, ai, *, question: str, history: Optional[list] = None, groups: Optional[dict] = None,
                     lang: str = "ja", known_stops=()) -> dict:
    """Answer the planner's question about the baseline (P2), optionally with the R9 grouped counts."""
    base = baseline_data(snapshot)
    data = {"baseline": base, **({"groups": groups} if groups else {})}
    counts = set(base["counts"].values()) | {len(base["outings"])}
    if groups:
        counts |= {v for _, v in _walk(groups) if isinstance(v, int) and not isinstance(v, bool)}
    system = BASELINE_SYSTEM.format(language=LANGUAGES.get(lang, LANGUAGES["ja"]))
    return _ask(ai, system, data, "", question, history, baseline_summary(base, lang),
                lambda p, asked: _check_planner(p["answer"], p["cited_fields"], data, known_stops, asked,
                                                ("baseline.", "groups."), {o["outing_id"] for o in base["outings"]},
                                                counts, "baseline"),
                lang=lang, fixed_citations=("baseline.baseline_id", "baseline.counts", "baseline.outings"))
