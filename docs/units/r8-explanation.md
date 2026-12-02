# Unit: explanation and follow-up questions (R8a–R8c, planner P1 and P2)

Related: the [journey check](r3-journey-check.md) (the result being explained) and the build brief §2 (R8a–R8c,
D-45). Current status is in [plan.md](../plan.md#current-status) only.

## Goal

Explain one checked outing in plain language, citing the data used or saying what is uncertain (R8a); answer
follow-up questions using only that result and its data (R8c); and still show the result and its reason when the
explanation is unavailable (R8b). For the planner (P1, Tier 2): explain what one timetable change (an R6 scenario)
does to the reference outings, and answer questions about it. Code calculates; the AI only explains.

## Input and output

`explain(outing, result, ai, question=None, history=None, lang="ja", known_stops=())` in `src/lwd/explain/`.
Returns `source` (`ai` or `fixed`), `text`, `cited_fields`, `uncertain`, `ai_problem` (why the fixed sentence was
used, or empty) and `ai_reply` (the original answer retained for evaluation, including discarded answers). The web
screen shows the checked answer or fixed text, never raw provider errors or discarded answers. Command:

```
uv run --extra ai python scripts/explain_outing.py outings/tc-001.json [--question "..."] [--lang en]
```

Planner (P1): `explain_comparison(comparison, ai, question=None, history=None, lang="ja", known_stops=())`, where
`comparison` is the output of `lwd.engine.scenarios.compare` (the scenario, the counts per label and each outing's
results before and after). Same return shape. Command: `uv run --extra ai python scripts/compare_scenario.py
scenarios/s1-remove-ks-1135.json --explain [--question "..."] [--lang en]`.

## How it works

1. The AI receives only `{"outing", "result"}` as JSON (fictional outings and results computed from the public
   timetable; no personal data), with rules: use only facts in the data, say "works by the published timetable",
   say what is missing, reply in JSON (`answer`, `cited_fields`, `uncertain`).
   Resident, scenario and baseline prompts also forbid deriving counts, totals, percentages, rates or even
   qualitative comparisons of derived shares. A supplied journey does not establish that a bus is the only,
   last or unique option; that claim requires an explicit structured fact. Answers and uncertainty should
   address the requested question. These are instructions to the model, not additional semantic proof from
   the code checks, so live answers still need review. Uncertainty must not contradict supplied facts, reasons
   or timetable backups. Internal identifiers do not establish service problems. Resident fare comparisons
   are limited to the supplied adult cash/pass options, and grouped counts cannot inherit reasons from
   unrelated reference outings. Citation instructions require complete paths from the DATA root, retaining
   the outing/result, comparison or baseline/groups prefix; an invalid path is still rejected.
   For a taxi question with no taxi data, describe the limit as "Taxi information is not included in this
   version yet", translated into the requested language. "Yet" does not promise future coverage or establish
   taxi availability, fares or journey times.
2. Code checks the reply before showing it. Every clock time (`8:13`, `8時13分`, `9時半`), yen amount (`1,200円`,
   `¥500`), number of minutes and known stop name in the answer must be in the data or in the person's own
   questions, and every cited field must exist in the data. Otherwise the answer is discarded.
3. Fixed sentence (R8b, D-45/D-46/D-49): with no AI configured, an AI error, a refusal, a reply that is not the
   expected JSON, or a discarded answer, show the result's own `reason` (resident) or the code-written summary
   (planner). For a nonblank question, prepend an English or Japanese notice that a verified answer could not be
   provided, and add an `uncertain` item saying the summary covers only the existing calculation. This does not
   answer a proposed new condition or rerun the engine. Fixed citations are deterministic paths into that same
   data, retained only if the paths exist: `result.reason`; `comparison.title`, `comparison.counts` and
   `comparison.outings`; or `baseline.baseline_id`, `baseline.counts` and `baseline.outings`. The calculated result
   stays unchanged. Raw errors and discarded replies remain evaluation diagnostics, not screen content.
4. Connection (D-45): the MIT Parley API in the Anthropic Messages format (`https://parley.api.mit.edu`, Bearer
   key), through the official `anthropic` package, an optional extra (`uv sync --extra ai`). Model
   `claude-opus-5-5`, effort `low`. Settings `LWD_AI_API_KEY`, `LWD_AI_BASE_URL`, `LWD_AI_MODEL` in the environment
   or the git-ignored `.env`; the key is never printed. On Bedrock (where Parley runs Claude), a requested reply
   format is best-effort and server-side fallback after a refusal is not available, so step 2 and step 3 matter.
5. Planner (P1, D-46): the same steps with `{"comparison"}` as the data and planner rules (the outings are a small
   fictional set, not residents; never treat "unresolved" as "no effect"; no passenger numbers, costs or
   recommendations). The introduction calls them a "small set of reference outings" without repeating
   "fictional" there. The scenario panel separately labels the data as fictional demonstration outings, not
   resident or passenger counts. The answer must still distinguish outing counts from people; if asked about
   the data's origin or realism, it must explain that these are fictional cases, not observed residents' trips.
   Before saying information is absent, inspect both structured fields and supplied reason text. Name the
   specific outing and missing fact; do not generalize one outing's absent field to the entire set. A missing
   dedicated date field does not erase a date present in a reason. Use supplied dates as given, without
   inferring another outing's date from the scenario title or internal identifiers.
   The check adds: every count of outings (`2件`, `3 outings`) must be one of the counts or the
   number of outings, and every outing id (`hc-001`) must be in the comparison; cited fields must start with
   `comparison.`. The fixed text is a summary written by code: the counts and the outings for each label except
   "unchanged". Yen amounts written inside the data's text (for example a reason's "budget of ¥400") count as data,
   for residents too. Not checked: whether a sentence pairs an outing with the right label.

## Tests

`tests/test_explain.py` (a fake AI, no network): without an AI, AI error, refusal and non-JSON fall back to
the fixed sentence; a fenced JSON reply is read; a grounded answer is shown with its citations and uncertainty;
answers with a time, yen amount, minutes or known stop not in the data are discarded; a cited field that does not
exist is discarded; facts from the outing itself and from the person's question are allowed; follow-up questions
carry the same data and earlier turns; the AI is sent only outing and result and the rules; Japanese or English;
configuration without key, endpoint or model gives no AI. Real calls (Nov 24, 3): tc-001 explained in Japanese
(shown); a follow-up "what if the hospital ends at 12:00" first discarded for repeating 12:00 from the question,
then, after allowing the person's own facts, answered that the data do not say; hc-002 explained in English (shown).

`tests/test_explain_comparison.py`: fixed summary in English and Japanese; AI error; a grounded answer is
shown; only the comparison and the planner rules are sent; follow-up question; wrong counts (Japanese and English),
an outing id not in the comparison, a time not in it and a cited field outside it are discarded; a yen amount in a
reason's text is data; `compare` counts the labels. Real call (Nov 25): S1 in Japanese, first discarded for "¥400"
(tc-004's budget, only in a reason's text), then, after the fix, shown: worsened hc-001 and tc-001, unchanged 7,
unresolved hc-005, with the uncertain points (no home time after the change, no delay data, fictional outings).

Question-fallback regressions check the English/Japanese notice, explicit uncertainty, valid deterministic
citations and unchanged calculations across resident, comparison and baseline explanations. The comparison
tests cover unconfigured AI, provider failure, malformed output and unsupported claims. A replay of a recorded
discarded answer verifies fallback behavior without a new model call; it is not a new human-graded evaluation.

## Planner questions on the baseline (P2, Tier 3; D-49)

`explain_baseline(snapshot, ai, question=..., groups=None, lang="ja")` answers the planner's question about the
stored baseline (the versioned reference outings and results, `lwd.data.baseline`), optionally with the R9 grouped
counts. The AI gets `{"baseline"}` (its id, feed, counts per status and each outing with its result) and, if given,
`{"groups"}`. Checks as for P1: outing ids must be in the baseline; counts must be among the counts in the data;
cited fields start with `baseline.` or `groups.`. Fixed text: a summary of the baseline by status, written by code.
Command: `uv run --extra ai python scripts/ask_planner.py --question "..." [--groups area] [--lang en]`. Tests:
`tests/test_explain_baseline.py`. Real call (Nov 25, with groups by area): named hc-002 and hc-004 as failing
with their reasons, hc-005 as unresolved (not "no buses"), and 松井田 as the area with most failing checks. The AI
also compared shares by area itself (13 of 18 against 22 of 31), arithmetic not in the data that the checks cannot
see. `prepare_demo.py` creates a new immutable baseline when inputs, results or provenance change; it retains
older snapshots and leaves accounts untouched. Identical content returns the same snapshot. P2 uses the stored
snapshot selected by the application, not a live recomputation. The active demo baseline is reported in plan.md Current status.

## Evaluation ([P] = 10 for Tier 2, 20 for Tier 3; D-47)

`evals/r8-prompts.json` holds the prompts: an outing (resident), a scenario (planner) or a question on the stored
baseline, optionally with R9 groups (baseline); an optional question; the language; what a good answer must do
(`good_answer`, for the person grading); and `must_admit_unknown` where the data cannot answer. p01–p10 are the
Tier 2 set, p01–p20 the Tier 3 set. `uv run --extra ai python scripts/run_r8_eval.py` runs them and saves
`evals/results/r8-<time>.json` with, per prompt, what the AI said (`ai_reply`, kept even when discarded), what was
shown, why it was discarded, and an empty `grade`. A person grades each one `correct`, `invented`, `missing` or
`wrong`, with a note; `--summary FILE` prints the counts. Code never marks an answer correct; it only flags a
`must_admit_unknown` prompt whose answer lists nothing as uncertain. Logic in `src/lwd/explain/evaluate.py`;
`tests/test_r8_eval.py` (fake AI). Taka reviewed and retained the 20 prompts on Nov 27 when approving D-47;
the dated approval record is below. A later code fix does not rewrite that prompt approval or a prior run's grades.

**The AI never sees expected answers or notes.** `input_only` removes `expected`, `reference_check`, `about` and the
other metadata fields from an outing (and its destination) before anything is sent; the reference outing files
carry them, so without this the AI would be given the answer.

**Preserve evaluation evidence.** `evals/results/r8-20261125-1128.json` is the historical 20-prompt run graded by
Taka on Nov 25 after Claude Code drafted the grades (decision log, 17:11). It includes the p16 discarded answer
and the old fixed summary; a fallback correction must not retroactively change its `missing` grade. Record a
regression replay separately, identify the original run, and distinguish displayed answers from discarded model
output. Current validation figures and remaining human review belong in [plan.md](../plan.md#current-status). Taka's usefulness concern is
preserved in the Nov 25 17:14 entry. The earlier runs (11:07, 11:18, 11:23) are not to be graded: resident prompts
were sent the outing files' expected answers and notes, and 11:18 also had the "2時間" bug. Graders should also
inspect arithmetic not supplied by code, such as p18 comparing area shares, rather than treating passing code
checks as semantic proof.

**Budget-only continuation.** When a provider budget prevents a subset from returning any model reply, those
prompts may be continued separately if code, approved questions, model and exact provider inputs still match.
Keep the interrupted record intact and record per-row sources and file hashes in a two-stage completion record.
This is not a fresh single-batch evaluation or permission to replace weak answers. Human grading still covers
all 20 displayed answers, including any remaining fallback.

## Not in this unit

Screen layout and route authorization (Alex; [workspace unit](midpoint-workspaces.md)), and calculating a new
outing from a question. Under D-52, the resident application offers a button labelled with the next calendar
date after the checked outing's date. Only an explicit click starts the ordinary deterministic check for that
date with the other outing conditions unchanged. Asking about another day or receiving an explanation does
not activate that action. The 20-prompt evaluation is part of this unit. The explanation client exposes no
action tools or tool-execution loop; the dated button belongs to the workspace, not the AI layer.

## Decision log

Newest first. Old entries are not rewritten.

### 2026-11-29 16:14:16.054 (Boston) — Clarify the class access-control assessment wording

- **Request:** Alex asked to describe access control as a pass for implemented UI/API checks, with AI-action-tool testing not applicable to the class project and possible ODPT tools still under discussion.
- **Wording:** Updated only the latest bilingual assessment in [plan.md Current status](../plan.md#current-status), stating the absence of class AI action tools as the reason for non-applicability. Preserved historical assessments and the distinction between an inapplicable test and a passed test.
- **Boundary:** No implementation or scope change under D-45/D-46/D-49, and no approval of ODPT tool calling or D-32; this is assessment wording, not a new design decision.

### 2026-11-29 16:04:17.898 (Boston) — Clarify AI action tools and the ODPT proposals (D-32/D-45/D-46/D-49)

- **Question:** What is an AI action tool, and was it committed to for ODPT?
- **Clarification:** A model-callable tool lets the AI request an application function, such as checking a different date, retrieving authorized evidence or comparing a proposed timetable. A tool can be read-only or change stored state. The application executes the function and enforces permissions; the model does not grant itself access. The explanation client supplies no tool definitions or execution loop. The D-52 next-day button is an explicit user action, not an AI tool.
- **Scope reviewed:** OR6/R12 describe resident alternatives, and OR12/R17/R18 describe planner change search. D-32 and the D-33 build order are open proposals. Those functions can use ordinary code with AI explaining calculated results; they do not establish an accepted commitment to AI tool calling. The proposal's AI-tool access-test wording is distinct from a decision to implement such tools.
- **Disposition:** Explanation of the existing boundary only; no feature, scope or acceptance decision, and no body or current-status change.

### 2026-11-29 15:52:47.197 (Boston) — Approve p16 and close the acceptance review (D-47)

- **Question:** does Alex approve the remaining p16 answer, which explains only the supplied scenario and
  says that no replacement timetable has been evaluated?
- **Decision:** Alex said **“p16 approved”**. Together with the explicit p17–p20 approval at 15:46:29.896,
  this completes human review of the 20 selected answers under D-47. It does not approve an ODPT
  alternative-timetable search or expand the class scope.
- **Evidence:** the [acceptance index](../../evals/results/r8-final-human-review-20261129.json) selects original
  p01–p14 and p16–p20 from the two-stage evaluation, plus the separately approved corrected p15. Source
  answers, per-row provenance and wording/usefulness notes remain intact. The original p15 remains excluded
  and ungraded; the historical November 25 result is unchanged. This is acceptance across recorded instruction
  versions, not a fresh all-20 run on the latest code or a new test result.
- **Body changes:** no explanation-contract change. Record the confirmation here and the completed AI
  reliability condition in plan.md; usability, reproduction and video work retain their separate requirements.

### 2026-11-29 15:28:22.486 (Boston) — Approve the separate corrected p15 (D-47)

- **Question:** does Alex approve the new p15 answer from the separate live check, after reviewing its answer
  and uncertainty?
- **Decision:** Alex replied **“Yes”**, approving that answer as `correct` under the existing D-47 review.
  This approval applies to p15 in [the 15:16:12 live record](../../evals/results/r8-p15-live-20261129-151612.json),
  not the original p15 in the completed two-stage evaluation, and does not approve p16–p20.
- **Evidence and recording:** retain the live record unchanged and put the grade and confirmation in its
  [human-review derivative](../../evals/results/r8-p15-live-20261129-151612-human-reviewed.json).
  The [acceptance index](../../evals/results/r8-final-human-review-20261129.json) references original p01–p14,
  this corrected p15, and original p16–p20, with each of the 20 prompt IDs listed once and source provenance
  preserved. It explicitly selects the new p15 for acceptance; it does not replace a source row or represent
  a new 20-prompt execution. The original p15 remains unapproved in its original-answer review record.
- **Body changes:** none to the explanation contract. Record the new confirmation here and update approval
  counts only in plan.md. This is grading under D-47, not a new design decision, model run or full-suite check.

### 2026-11-29 15:10:58.977 — Approve p11–p14 and request a separate p15 correction (D-46/D-47)

- **Question:** which original answers are approved, and how should p15's overly broad uncertainty be corrected?
- **Decision:** Alex explicitly approved the original p11–p14 and requested changes to p15. This does not
  approve the original p15 or an answer that has not yet been produced. Record the four approvals in the
  separate human-review record without changing the source evaluation.
- **Evidence:** p15 says outing dates are not given, but the supplied reason text contains dates for hc-004,
  hc-005 and tc-002. Its narrower uncertainty about hc-002's date is supported. Counts and journey effects
  match the comparison; the correction concerns how missing information is described.
- **Considered:** rewrite the recorded answer manually, insert a new answer into the old 20-prompt record,
  or clarify the general scenario instructions and retain a separate audited live check.
- **Chosen method:** use the separate check. Missing-information claims must name the relevant outing or
  field, and supplied reason text counts as evidence even without a dedicated date field. Do not add
  case-specific expected answers, change the engine result or relax existing validation. Keep the original
  answer and all earlier evidence; a new response requires its own human review under D-47.
- **Dated verification:** 73 existing explanation/evaluation tests passed in 11.04 seconds after the final
  instruction edit. The [first targeted attempt](../../evals/results/r8-p15-live-20261129-151439.json)
  returned an API connection error, with no model reply, and displayed the unchanged fixed summary. Retain
  this attempt; it does not demonstrate a corrected model answer.
- **Separate live result:** [r8-p15-live-20261129-151612.json](../../evals/results/r8-p15-live-20261129-151612.json)
  ran at 15:16:12–15:16:37 Boston and displayed one AI answer, with no rejection, fallback or flag. The answer
  limits date uncertainty to hc-002 while retaining hc-005's date and unresolved result. The supplied counts,
  journey times and adult cash/pass fares are preserved. Content review proposes `correct`; the authoritative
  grade remains null. The audited request excludes expected answers and review notes. This is a separate
  targeted check, not a full 20-prompt rerun or a replacement in the frozen record. The running server was not
  restarted during the work.
- **Body changes:** document the general distinction between an absent field and facts already supplied in
  other fields, including the ban on inferring dates from scenario titles or internal identifiers. Current
  approval counts belong only in plan.md.

### 2026-11-29 13:46:21.338 — Keep the dated next-day check separate from AI explanations (D-52)

- **Question:** how should a resident act on the explanation that another date needs a new timetable check?
- **Considered:** editing the date manually, letting a natural-language question trigger recalculation, or
  offering an explicit button showing the target date.
- **Decision:** Alex chose the dated button. The target is the calendar day after the checked outing's date,
  not an inferred date from the computer clock. The application keeps the other outing conditions and runs
  the deterministic check only when the person clicks. A question or AI reply cannot activate it.
  This records Alex's explicit choice; it does not infer Taka's approval.
- **Boundary:** D-52 covers the workspace action. D-45/D-46 still give the AI only supplied results to explain;
  no action tools, automatic rerun or alternative-timetable search are added. The button does not change a
  recorded answer's human grade or replace evidence in the frozen 20-prompt evaluation.
- **Body changes:** clarify the next-day application's responsibility and the explanation layer's unchanged
  boundary under "Not in this unit"; implementation detail belongs in the [workspace unit](midpoint-workspaces.md).

### 2026-11-29 13:43:40.400 — Refine taxi and reference-outing wording (D-45/D-46)

- **Question:** can p08 say taxi information is not included "yet", and can p10 omit "fictional" from its
  introductory reference-outing sentence while keeping the data's nature clear elsewhere?
- **Considered:** repeat the full data label in each introduction, or use the requested wording with a separate
  visible disclosure and preserve a truthful answer when the origin or realism of the cases is asked about.
- **Implementation:** refine the existing resident and scenario instructions generally. When taxi information
  is absent, say it is not included in this version yet, without promising future coverage. Call the planner's
  input a small set of reference outings in the introduction; keep the scenario panel's separate fictional-data
  label and the rule to explain their fictional origin when asked. No resident/passenger counts or taxi facts
  are invented. These wording refinements remain within D-45/D-46; they do not add taxi service or observed trips.
- **Dated verification:** [r8-wording-live-20261129-140100.json](../../evals/results/r8-wording-live-20261129-140100.json)
  records two live answers, both displayed, with no rejected answers, fallbacks or flags. Review against the
  exact sent DATA found the requested wording, valid citations and supported uncertainty, and proposed
  `correct` for both. The proposals are not human approval; the two authoritative grades remain null in that
  record. Expected answers and review notes were not sent to the model.
- **Evidence boundary:** retain this targeted check separately. It does not replace either answer in the frozen
  20-prompt records, rerun the full evaluation, or extend the five existing human approvals to new answers.
- **Body changes:** add the taxi wording rule and clarify the scenario introduction and separate disclosure.

### 2026-11-29 11:31:28.299 — Continue only the five budget-blocked prompts (D-47)

- **Question:** after updating the Parley budget, can the latest evaluation continue from its 15 live answers?
- **Process:** yes. The prompts are independent requests, with no shared conversation. Preserve p01–p15 from
  `r8-final-live-20261129-044808.json` exactly; call only p16–p20, whose recorded failures were budget errors
  with no model reply. Verify the code/prompt hashes and exact supplied DATA, system instructions and question
  against the interrupted run before calling the provider. A mismatch prevents this continuation.
- **Evidence:** retain the original 20-row interrupted record and its five errors. Save the five new responses
  separately. A completed 20-prompt record must name both stages, source file hashes and the source of every
  row; label it a budget continuation, not a fresh single-batch run. Do not select better answers from older runs.
- **Grading:** preserve null authoritative grades until a person reviews all 20 displayed answers and any raw
  rejected output. The same good-answer criteria, model and D-47 human-review requirement apply.
- **Body changes:** clarify how a budget-only interruption can be continued without silently replacing evidence;
  this is an evaluation-process choice, not a new feature or changed pass condition.

### 2026-11-29 04:49:03.230 — Require complete citation paths in the existing reply format (D-45/D-46/D-49)

- **Question:** why did the second full rerun reject a useful answer to the question about tomorrow?
- **Evidence before the edit:** in `evals/results/r8-final-live-20261129-044142.json`, p06 cited
  `destinations.0.stop` instead of `outing.destinations.0.stop`. Its correct date-specific explanation was
  discarded; the safe fixed display did not supply the original rubric's advice to check the new date.
  Draft semantic review therefore retains this as a missing displayed answer, not an automatic pass for abstaining.
- **Implementation:** explicitly require complete existing paths with the root prefix for each of the three
  explanation modes. This clarifies the existing validation contract; it does not repair or accept an invalid
  citation, change the fallback, add expected answers or change the question set.
- **Verification:** the captured invalid citation precedes the edit; all 73 existing explanation/evaluation tests
  passed afterwards. Preserve this second run and rerun the complete approved set separately. Human grades
  remain unset until review; do not splice successful answers across runs or erase raw failures.
- **Body changes:** document complete-path guidance under the existing grounding procedure.

### 2026-11-29 04:42:02.867 — Re-evaluate uncertainty against supplied evidence (D-45/D-46/D-47/D-49)

- **Question:** can a fresh evaluation close the historical missing p16 answer without changing old grades?
- **Evidence before the edit:** a separate live p16 pilot supplied an explicit, cited limitation. The first full
  rerun, `evals/results/r8-final-live-20261129-043236.json`, displayed all 20 answers, but draft semantic review
  found p01 denying supplied backup information and p14 suggesting transfers might overcome a date with no
  service in the checked feed. Technical acceptance therefore did not establish correctness. Fare and
  identifier wording also needed qualification. This run is retained, with authoritative grades unset.
- **Implementation:** clarify the existing grounding instructions, not the journey calculation or data contract.
  Uncertainty must respect supplied facts/reasons/backups; identifiers do not prove service problems; adult
  cash/pass comparisons do not establish the cheapest fare for every rider; group reasons cannot be borrowed
  from reference outings. No expected answers, case-specific values or new alternative-timetable feature are added.
- **Verification method:** the retained live failures precede the instruction edit; 73 existing explanation and
  evaluation tests passed afterwards. Rerun all 20 approved prompts as one separately named batch, never splice
  a successful pilot into a batch. Keep historical hashes and per-request provenance; human grading remains
  required by D-47. The original p17 note describes five cases, so review against the actual 16-case DATA;
  p12 must not invent earlier departures merely because the old grading note mentions them.
- **Body changes:** clarify grounding boundaries and correct the baseline-status pointer to plan.md.

### 2026-11-27 17:47:43.963 — Alex accepts the revised fallback (D-45/D-46/D-49)

- **Question:** does the revised fallback clearly distinguish an unverified answer from the existing calculation?
- **Decision:** after reviewing the displayed notice, calculated summary, citations and uncertainty statement,
  Alex wrote “I approve D-50 and revised fallback”. Record acceptance of this behavior in the supplemental
  p16 replay; this is not a new design scope or a new human grade for each reconstructed row.
- **Evidence boundary:** keep the original 20-prompt run and its 19 correct / 1 missing / 0 invented / 0 wrong
  grades unchanged. The replay remains a fake-client regression, not a new live 20-prompt evaluation.
  Per-row display/raw-answer grades remain unset; acceptance is stored separately with the exact user statement.
- **Body changes:** no further implementation change; add this acceptance record and link its current status from README.

### 2026-11-27 16:59:07 — Keep live explanations within calculated evidence (D-45/D-46/D-49)

- **Question:** how should the prompts address an extra comparison of area failure shares and a claim about
  the only return bus, neither supplied as a calculated fact in the displayed evidence?
- **Considered:** derive more statistics in code, relax checks, or clarify the existing evidence-only contract.
- **Implementation:** clarify the three prompts to prohibit derived statistics and unsupported uniqueness
  claims, focus on the question, and list only relevant missing facts. The engine, supplied evidence, fact
  checks and fallback remain unchanged; no new scope decision is introduced.
- **Body changes:** explicit instruction boundaries above. Historical evaluation grades remain intact;
  the README distinguishes focused regression checks from fresh live review.

### 2026-11-27 16:42:20 — Clarify unanswered-question fallbacks (D-45/D-46/D-49)

- **Question:** can the fixed summary be mistaken for an answer to a question when the model output was rejected,
  as in p16 of the Nov 25 evaluation?
- **Considered:** retain the generic summary alone, or explicitly distinguish the unverified answer from the
  existing code-calculated evidence without inventing a new scenario or accepting the rejected model text.
- **Implementation:** under the existing fallback contracts, all failure paths add a localized notice and
  uncertainty item for a nonblank question, and cite only existing deterministic summary fields. Calculations
  remain unchanged; raw errors and discarded replies are not rendered. This is a clarification of the agreed
  behavior, not a new scope decision or a human approval recorded by the AI.
- **Evidence handling:** preserve the historical run and its grades; keep the
  [p16 regression replay](../../evals/results/r8-p16-fallback-replay-20261127-164143.json) separate from live-model
  evaluation and human grading. Current outcomes and remaining review stay in README.
- **Body changes:** fallback behavior and regression coverage, immutable baseline contract, approved prompt-set
  provenance, and evaluation boundaries; removed stale test counts and the exclusion of the 20-prompt evaluation.

### 2026-11-27 14:55 — D-47 approved; the 20 prompts kept as drafted (Taka)

- **Question:** does Taka approve D-47, and are the 20 prompts and their good answers acceptable?
- **Decided:** yes to both (Taka, 14:55, "1,2,3は承認で"). D-47 is accepted (Alex agreed Nov 26). The prompt file
  says "reviewed by Taka on 2026-11-27 and kept as drafted". Taka also approved D-50 (Alex's approval not recorded).
- **Body changes:** none.

### 2026-11-25 17:14 — No change to the explanation for now (Taka)

- **Question:** send more computed facts and shorten the uncertain list (the open point of 17:11)?
- **Decided:** no (Taka, 17:14, "結構です"). Taka's view, recorded as said: the AI answers "I don't know" so often
  that it seems pointless ("わからないばかり答えてきて意味がないなと思う"); how useful it is cannot be judged until the
  finished screens are seen.
- **Body changes:** the paragraph on the graded run.

### 2026-11-25 17:11 — Run 1128 graded; too many "not known" answers (Claude Code, asked by Taka)

- **Question:** can Claude Code grade the 20 answers (Taka, 16:52)? Then Taka: "AIの説明がわかりませんばかりでAIを使う意味がない"
  (17:11).
- **Considered:** Claude Code grades alone (the same model family grading its own answers is not an evaluation), or
  Claude Code drafts and Taka decides the doubtful ones.
- **Decided:** Claude Code drafted every grade with a reason; Taka confirmed them as drafted, including the four
  doubtful ones (p07, p09, p12 correct; p16 missing). Result: 19 correct, 1 missing, 0 invented, 0 wrong.
- **Left open:** Taka's point. The 20 answers list 71 uncertain items. Many are things the code knows but does not
  send (the arrival time when late, the last bus back, the buses just missed at a transfer, the clock times of a
  time band); many repeat the same note (no delay data). Whether to send more computed facts and keep the uncertain
  list to the question is for Taka to decide; it would change what D-45 sends, so it needs a register row.
- **Body changes:** the paragraph on the graded run.

### 2026-11-25 11:28 — 20 prompts; the AI was being sent expected answers; "2時間" read as 2:00

- **Question:** two faults found while running the 20 prompts, and the Tier 3 prompt set.
- **Found:** (1) the resident explanation sent the whole outing file, including `expected`, `reference_check` and
  `about`, so the AI saw the expected answer and the hand-check reasoning (p12 quoted "the reference note"). This
  applies to every real resident call so far (Nov 24 and the 11:07, 11:18 and 11:23 runs). (2) The check read
  "2時間" (two hours) as the clock time 2:00 and discarded a correct answer (p11, 11:18).
- **Decided (Claude Code; fixes to keep to the existing rules, not new choices):** `input_only` strips metadata
  before sending, for residents and the baseline; "N時間" is not a clock time. 10 more prompts (p11–p20: 4
  resident, 2 planner, 4 baseline) and the harness runs baseline prompts. The run to grade is 11:28.
- **Body changes:** the evaluation section (rewritten: prompt kinds, `input_only`, the run to grade). Tests for both
  faults were written and run red before the fixes. One earlier test changed: the prompt set may now include the
  baseline kind.

### 2026-11-25 11:12 — Planner questions on the baseline (P2, D-49)

- **Question:** what does the AI get when the planner asks about the baseline, and how is the answer checked?
- **Considered:** the live reference outings or the stored, versioned baseline the planner screen shows; with or
  without the R9 groups.
- **Decided (proposed by Claude Code, within the order Taka approved; details not yet approved):** the stored
  baseline, with the R9 groups on request; P1's checks shared (`_check_planner`), with the baseline's ids and
  counts; a code-written summary as the fallback.
- **Body changes:** new section on P2; "not in this unit" drops P2. Tests were run red first (import error).

### 2026-11-25 11:08 — Evaluation harness and the first 10 prompts (D-47)

- **Question:** how is R8 evaluated with [P] prompts, given that the code check already blocks the facts it can
  check?
- **Considered:** grading by code (only the checkable facts, already blocked by construction) or by a person;
  recording only what was shown, or also the AI's own reply.
- **Decided (proposed by Claude Code, not yet approved):** a person grades every answer; the harness records the AI's
  own reply too, so the discard rate is measured and nothing is hidden; 10 draft prompts (8 resident, 2 planner, 5
  needing an unknown admitted) for Taka to review; the explanation layer now also returns `ai_reply`.
- **Body changes:** new section "Evaluation"; "not in this unit" keeps only the 20-prompt set and P2. Tests were run
  red first (import error, then the missing prompt file).

### 2026-11-25 11:02 — Planner explanation of a comparison (P1, D-46)

- **Question:** how does the planner AI explain a scenario comparison (Tier 2), and how is it kept to the data?
- **Considered:** a separate planner module, or the same layer with the comparison as the data; a separate
  command, or `--explain` on `compare_scenario.py` (one command, one comparison); English or Japanese by default.
- **Decided (proposed by Claude Code; Taka said "go ahead" to the plan, details not yet approved):** the same layer
  and checks, plus checks on counts of outings and outing ids; a code-written summary as the fallback; `--explain`
  on the existing command; Japanese by default, as for residents (Annaka's planners). `compare()` moved into the
  engine so the command and the explanation share it. Yen amounts inside the data's text now count as data, after
  the first real call was discarded for "¥400".
- **Body changes:** goal, input and output, step 5, tests, "not in this unit". Tests were run red first (import
  error); one test was then corrected (its fake results lacked `outward.leave_home`, which `classify` reads) and one
  asked for English explicitly, since the default is Japanese.

### 2026-11-24 15:22 — Unit created; MIT Parley; checks on the answer (D-45)

- **Question:** which AI, at what cost, and how to keep the AI from adding facts?
- **Considered:** the Claude API directly (paid); MIT Parley (MIT-managed, $30 a month of free API credits for
  graduate students; low/medium-risk data only); its docs (pasted by Taka): Anthropic Messages, OpenAI Chat
  Completions and Responses formats, Claude models on Bedrock. Model cost per explanation, roughly $0.014 on Opus
  5.5, within the free credit.
- **Decided:** Parley, Claude Opus 5.5, the `anthropic` package as an optional extra, each person's own key in
  `.env` (Taka, 14:44–15:18). Code checks every time, amount, number of minutes and stop name; facts from the
  person's own question are allowed (added after the first real follow-up was discarded for repeating "12:00").
  Alex's agreement not recorded.
- **Body changes:** the whole body (new unit). The tests were written before the code but not run red first (a
  slip); one test was then corrected (it parsed the instruction after the data as JSON).

---

# 単位：説明と続けての質問（R8a〜R8c、担当者の P1 と P2）

関連：[判定の単位](r3-journey-check.md)（説明する結果）、build brief 2節（R8a〜R8c、D-45）。今の状態は [plan.md](../plan.md#今の状態) だけに書く。

## 目的

判定した外出を、使ったデータを示すか、分からないことを言いながら、ふつうのことばで説明する（R8a）。その結果とデータだけを使って続けての質問に答える（R8c）。
説明が使えないときも、結果と理由は出す（R8b）。担当者向け（P1、Tier 2）：時刻表の変更1つ（R6 のシナリオ）が参照の外出にどう効くかを説明し、質問に答える。
計算するのはコードで、AI は説明するだけ。

## 入力と出力

`src/lwd/explain/` の `explain(outing, result, ai, question=None, history=None, lang="ja", known_stops=())`。`source`（`ai` か `fixed`）、`text`、
`cited_fields`、`uncertain`、`ai_problem`（決まった文にした理由。なければ空）、`ai_reply`（捨てた場合も評価のために残す元の回答）を返す。
画面には確認済みの答えか定型文を出し、生のプロバイダーエラーや捨てた回答は出さない。コマンドは英語版のとおり。

担当者（P1）：`explain_comparison(comparison, ai, question=None, history=None, lang="ja", known_stops=())`。`comparison` は
`lwd.engine.scenarios.compare` の出力（シナリオ、ラベルごとの件数、外出ごとの変更前と後の結果）。返す形は同じ。コマンドは `compare_scenario.py` に
`--explain` を付ける（英語版のとおり）。

## しくみ

1. AI に渡すのは `{"outing", "result"}` の JSON だけ（架空の外出と、公開された時刻表から計算した結果。個人情報はない）。決まり：データにあることだけを使う、
   「時刻表のうえでは行ける」と言う、足りないことは言う、JSON（`answer`、`cited_fields`、`uncertain`）で答える
   住民・比較・基準の指示は、件数・合計・割合・率の計算や、計算していない割合の定性的な比較も禁止する。表示された経路だけで
   「唯一」「最終」の便とは言えず、構造化されたデータにその事実が必要。説明と不明点は質問に関係するものに絞る。
   これはモデルへの指示であり、コードが意味全体を証明するものではないため、実際の回答の確認は必要。
   不明点は渡した事実・理由・時刻表上の予備経路と矛盾してはならず、内部IDだけから運行上の問題を推測しない。
   住民の運賃比較は渡した大人の現金・1日券に限り、集計の理由を別の参照外出から推定しない。引用はDATAのルートからの
   完全なパスで、outing/result・comparison・baseline/groupsの接頭辞を残すよう指示する。不正なパスは引き続き捨てる
   タクシーについて質問され、そのデータがない場合は、指定された言語で「タクシーの情報は、このバージョンにはまだ含まれていません」と
   説明する。「まだ」は将来の対応を約束するものではなく、利用可否・運賃・所要時間を示すものでもない
2. 答えを出す前にコードが確かめる。答えに出てくる時刻（`8:13`、`8時13分`、`9時半`）、金額（`1,200円`、`¥500`）、分数、知っている停留所名は、データか本人の
   質問の中になければならない。挙げた欄はデータになければならない。そうでなければ答えを捨てる
3. 決まった文（R8b、D-45/D-46/D-49）：AI の設定がない、AI のエラー、拒否、決まった JSON でない、答えを捨てた、のどれでも、住民にはエンジンが書く
   `reason`、担当者にはコードが書く要約を出す。空白でない質問があれば、根拠を確認できた回答を返せなかったことを英語または日本語で先に示し、
   要約は既存の計算結果だけであると `uncertain` にも記す。新しい条件への答えやエンジンの再実行ではない。定型文の引用先は同じデータ内に実在する
   項目だけにする：`result.reason`、比較では `comparison.title`・`comparison.counts`・`comparison.outings`、基準では
   `baseline.baseline_id`・`baseline.counts`・`baseline.outings`。計算した結果は変えない。生のエラーや捨てた答えは評価用の診断情報で、画面には出さない
4. 接続（D-45）：MIT の Parley API を Anthropic 形式で使う（`https://parley.api.mit.edu`、Bearer のキー）。公式の `anthropic` ライブラリは追加分
   （`uv sync --extra ai`）。モデルは `claude-opus-5-5`、effort は `low`。設定 `LWD_AI_API_KEY`、`LWD_AI_BASE_URL`、`LWD_AI_MODEL` は環境変数か、
   コミットしない `.env` に置き、キーは表示しない。Parley が Claude を動かす Bedrock では、答えの形の指定は守られる保証がなく、拒否されたときの自動の
   切り替えもないので、2 と 3 が大事
5. 担当者（P1、D-46）：データを `{"comparison"}` にし、担当者向けの決まり（外出は少数の架空のもので住民ではない、「判断できない」を「影響なし」と
   しない、乗客数・費用・提言は言わない）で同じ手順。導入では「少数の参照外出」と呼び、そこで「架空」を繰り返さない。
   シナリオ画面の別の表示には、架空のデモ外出であり住民数・利用者数ではないことを明記する。回答も外出件数と人数を区別し、
   データの出所や現実の移動かを聞かれたら、観測した住民の移動ではなく架空の例と説明する。
   情報がないと述べる前に、構造化された項目と渡した理由の文の両方を確認する。該当する外出と不足する事実を示し、
   ある外出に項目がないことを集合全体に広げない。専用の日付欄がなくても理由の文にある日付は使える。
   渡した日付はそのまま使い、シナリオ名や内部IDから別の外出の日付を推測しない。
   確認を足す：外出の件数（`2件`、`3 outings`）は件数のどれかか外出の総数、外出の ID（`hc-001`）は
   比較の中になければならない。挙げる欄は `comparison.` で始まる。決まった文は、コードが書く要約（件数と、「変化なし」以外のラベルの外出）。データの
   文の中の金額（理由の「budget of ¥400」など）もデータとみなす（住民向けも同じ）。確かめないこと：文が外出と正しいラベルを結びつけているか

## テスト

`tests/test_explain.py`（偽の AI で、ネットにはつながない）：AI なし・エラー・拒否・JSON でない答えは決まった文になる。```で囲んだ JSON も読む。データに
基づく答えは根拠と不確かな点と一緒に出す。データにない時刻・金額・分数・停留所を含む答えは捨てる。ない欄を挙げた答えは捨てる。外出そのものと本人の質問に
ある事実は使ってよい。続けての質問には同じデータと前のやりとりを付ける。AI に渡すのは外出と結果と決まりだけ。日本語か英語。キー・接続先・モデルが
なければ AI なし。本物での確認（11/24、3回）：tc-001 を日本語で説明（表示された）。「病院が12時に終わったら」という質問は、最初は質問にある 12:00 を
繰り返したので捨てられ、本人の事実を認めたあとは「データでは分からない」と答えた。hc-002 を英語で説明（表示された）。

`tests/test_explain_comparison.py`：決まった要約（英語と日本語）、AI のエラー、データに基づく答えは出す、渡すのは比較と担当者向けの決まりだけ、
続けての質問、間違った件数（日本語と英語）・比較にない外出の ID・比較にない時刻・比較の外の欄は捨てる、理由の文の中の金額はデータ、`compare` が
ラベルを数える。本物での確認（11/25）：S1 を日本語で。最初は「¥400」（tc-004 の予算で、理由の文の中にだけある）で捨てられ、直したあとは表示された：
悪化 hc-001 と tc-001、変化なし 7件、判断できない hc-005、不確かな点（変更後の帰宅時刻はない、遅れのデータはない、外出は架空）。

質問への定型文の回帰テストでは、住民・比較・基準の説明について、英語と日本語の注意文、明示的な不確実性、実在する項目への引用、計算結果の不変を確かめる。
比較のテストは、AI未設定・プロバイダー障害・形式の不正・根拠のない主張を含む。記録済みの捨てた回答を再生すれば、新しいモデル呼び出しなしで
定型文の動作を確認できるが、新しい人による採点済み評価にはならない。

## 基準への担当者の質問（P2、Tier 3。D-49）

`explain_baseline(snapshot, ai, question=..., groups=None, lang="ja")` は、保存した基準（版のついた参照の外出と結果、`lwd.data.baseline`）について、担当者の
質問に答える。R9 のまとめも渡せる。AI に渡すのは `{"baseline"}`（ID、フィード、結果ごとの数、外出と結果）と、あれば `{"groups"}`。確認は P1 と同じ：外出の
ID は基準の中、件数はデータの中の数のどれか、挙げる欄は `baseline.` か `groups.` で始まる。だめなときはコードが書く結果ごとの要約。コマンドは英語版のとおり。
テストは `tests/test_explain_baseline.py`。本物での確認（11/25、地域ごとのまとめつき）：行けないのは hc-002 と hc-004 で理由つき、hc-005 は判断できない
（「バスがない」ではない）、行けない判定がいちばん多い地域は松井田、と答えた。AI は地域ごとの割合（18件中13件と31件中22件）も自分で比べた。データにない計算で、
確認では見えない。`prepare_demo.py` は入力・結果・出典が変わると新しい変更不可の基準を作り、以前の基準を保存し、アカウントは変えない。
同じ内容なら同じ基準を返す。P2はアプリが選んだ保存済みの基準を使い、その場で再計算しない。使用中のデモ基準はplan.mdの「今の状態」に記載する。

## 評価（Tier 2 は [P] = 10、Tier 3 は 20。D-47）

問いは `evals/r8-prompts.json` にある：外出（住民）、シナリオ（担当者）、保存した基準への質問（基準。R9 のまとめを付けられる）。任意の質問、言語、
よい答えがすべきこと（`good_answer`、採点する人のため）、データでは答えられない問いには `must_admit_unknown`。p01〜p10 が Tier 2、p01〜p20 が Tier 3。
`scripts/run_r8_eval.py` で流すと、問いごとに AI が言ったこと（`ai_reply`、捨てたときも残す）、表示したもの、捨てた理由、空の `grade` を
`evals/results/r8-<時刻>.json` に保存する。人が `correct`・`invented`・`missing`・`wrong` で採点し、メモを書く。`--summary` で数を出す。コードは正解をつけない。
`must_admit_unknown` の問いで不確かな点が空の答えに印をつけるだけ。テストは `tests/test_r8_eval.py`（偽のAI）。Takaは11/27にD-47を承認するとき、
20問を確認して下書きのまま採用した（下の経緯）。後のコード修正で、その承認や過去の実行の採点を書き換えない。

**AI には期待値やメモを見せない。** `input_only` が、送る前に外出（と行き先）から `expected`、`reference_check`、`about` などのメタデータを取り除く。
参照の外出のファイルにはそれが入っているので、これがないと AI に答えを渡してしまう。

**評価の証拠を保存する。** `evals/results/r8-20261125-1128.json` は、Claude Codeの下書きを受けてTakaが11/25に採点した20問の過去の実行
（経緯17:11）。p16の捨てた回答と当時の定型文を含み、定型文を直しても過去の `missing` の採点は変えない。回帰確認の再生は元の実行を示して別に保存し、
表示した答えと捨てたモデルの出力を区別する。現在の検証値と人の確認の残りは [plan.md](../plan.md#今の状態) に記す。有用性についてのTakaの指摘は11/25 17:14の項目に残す。
それより前の実行（11:07・11:18・11:23）は採点しない：住民の問いに外出のファイルの期待値とメモが送られ、11:18には「2時間」の不具合もあった。
採点では、p18の地域ごとの割合比較など、コードが渡していない計算も調べる。コードの確認を通ったことを意味内容の正しさの証明にしない。

**予算だけによる中断の継続。** 予算のため一部の問にモデルの返答がなかった場合、コード・承認済みの質問・モデル・送信内容が同じなら、
その問だけを別に続けられる。中断した記録を保ち、2段階の完了記録に各行の出典とファイルのハッシュを示す。新しい一括評価や、
弱い答えを差し替える許可ではない。定型文が残る場合も含め、人が20件すべての表示回答を採点する。

## この単位でやらないこと

画面の配置と経路の権限制御（Alex、[画面の単位](midpoint-workspaces.md)）、質問から新しい外出を計算すること。
D-52では、住民アプリに、判定した外出の日付の翌日を明示したボタンを用意する。本人が明示的に押したときだけ、日付以外の条件を保って
通常の決定的な計算を行う。別の日を質問したり説明を受けたりしても、この操作は起動しない。20問の評価はこの単位に含む。
説明クライアントには操作ツールやツール実行処理はなく、日付つきのボタンはAI層ではなく画面の機能である。

## 経緯

新しい順。過去の項目は書き換えない。

### 2026-11-29 16:14:16.054（Boston）— 授業版のアクセス制御評価の表現を明確化

- **依頼：** Alexは実装済みUI/APIの検査についてアクセス制御を合格と表現し、授業ではAI操作ツールの検査を対象外、ODPTへの導入の可能性は検討中とするよう求めた。
- **表現：** [plan.mdの今の状態](../plan.md#今の状態)にある最新の英日評価のみを更新し、授業版にAI操作ツールがないことを対象外の理由として明記。過去の評価を保持し、対象外の検査と合格した検査を区別した。
- **境界：** D-45/D-46/D-49の実装や範囲を変えず、ODPTのツール呼び出しやD-32を承認しない。評価の表現であり、新しい設計決定ではない。

### 2026-11-29 16:04:17.898（Boston）— AI操作ツールとODPT案の区別（D-32/D-45/D-46/D-49）

- **質問：** AI操作ツールとは何か。ODPTで組み込むと合意していたか。
- **説明：** モデルが呼べるツールとは、別の日の判定、権限のある証拠の取得、変更した時刻表の比較など、アプリの関数の実行をAIが要求できる仕組み。読み取り専用にも保存内容を変える操作にも使える。関数を実行し権限を確認するのはアプリで、モデル自身がアクセスを許可するわけではない。説明クライアントにはツールの定義や実行処理がない。D-52の翌日ボタンは本人の明示的な操作で、AIツールではない。
- **確認した範囲：** OR6/R12は住民向けの代替、OR12/R17/R18は担当者向けの変更探索を扱う。D-32とD-33の作業順は未決の案。通常のコードが計算しAIが結果を説明する形でも実現でき、AIのツール呼び出しを採用する合意ではない。提案書のAIツール経由の権限試験という表現と、そのツールを実装する決定は別である。
- **扱い：** 既存の境界の説明のみ。機能・範囲・受入条件は決定せず、本文や現在の状態も変更しない。

### 2026-11-29 15:52:47.197（Boston）— p16を承認し受入確認を完了（D-47）

- **問い：** 渡されたシナリオだけを説明し、代替時刻表は未評価とする残りのp16をAlexは承認するか。
- **決定：** Alexは**「p16 approved」**と明示した。15:46:29.896のp17〜p20への明示的な承認と合わせ、
  選んだ20回答のD-47に基づく人の確認が完了した。ODPT向け代替時刻表探索の承認や授業の範囲拡張は含まない。
- **根拠：** [受入確認の索引](../../evals/results/r8-final-human-review-20261129.json)は、2段階の評価の元のp01〜p14・p16〜p20と、
  別に承認した修正後のp15を選ぶ。元の回答、行ごとの来歴、表現・有用性の指摘は保持する。
  元のp15は対象外・未採点のままで、11月25日の過去結果も変更しない。記録された複数の指示の版にまたがる受入であり、
  最新コードによる新しい全20問実行や、新しいテスト結果ではない。
- **本文の変更：** 説明の契約は変えない。ここに承認を記録し、AIの信頼性の条件の完了はplan.mdに記す。
  使いやすさ・再現・動画の作業は、それぞれの要件を維持する。

### 2026-11-29 15:28:22.486（Boston）— 別に修正したp15を承認（D-47）

- **問い：** 別の実AI確認で得た新しいp15について、回答・不明点を確認したAlexは承認するか。
- **決定：** Alexは**「Yes」**と答え、既存のD-47の確認としてこの回答を `correct` と承認した。
  対象は[15:16:12開始の実AI記録](../../evals/results/r8-p15-live-20261129-151612.json)のp15であり、
  2段階で完了した評価にある元のp15ではない。p16〜p20もこの承認には含めない。
- **根拠と記録：** 実AIの元記録は変更せず、その[人の確認用派生記録](../../evals/results/r8-p15-live-20261129-151612-human-reviewed.json)に
  採点と承認を残す。[受入確認の索引](../../evals/results/r8-final-human-review-20261129.json)は、元のp01〜p14、
  今回修正したp15、元のp16〜p20を参照し、20個の質問IDを重複なく記して出典の来歴を保持する。
  受入対象として新しいp15を明示して選ぶが、元の行を差し替えたり、新しい全20問実行と扱ったりしない。
  元のp15は、元の回答に対応する確認記録で未承認のまま残す。
- **本文の変更：** 説明の契約は変えない。この承認を経緯に追加し、承認件数の現状はplan.mdだけに更新する。
  D-47に基づく採点であり、新しい設計判断・モデル実行・全テストの確認ではない。

### 2026-11-29 15:10:58.977 — p11〜p14を承認し、p15を別に修正（D-46/D-47）

- **問い：** 元のどの回答を承認し、p15の広すぎる不明点をどう修正するか。
- **決定：** Alexは元のp11〜p14を明示的に承認し、p15の変更を依頼した。元のp15や、まだ生成していない回答への承認ではない。
  元の評価を変えず、別の人の確認記録に4件の承認を残す。
- **根拠：** p15は外出の日付がないと言うが、渡した理由の文にはhc-004・hc-005・tc-002の日付がある。
  hc-002の日付が不明という限定した説明は裏付けられる。件数と行程への影響は比較に一致し、修正対象は不足情報の表現である。
- **検討：** 記録済みの回答を手で直す、新しい回答を古い20問記録に差し込む、または一般的なシナリオ指示を明確にして別の送信記録つき実AI確認を残す。
- **選んだ方法：** 独立した確認を使う。不足情報は該当する外出や項目を示し、専用の日付欄がなくても渡した理由の文にある事実を根拠として扱う。
  ケース固有の期待する回答を加えず、計算結果や既存の検証条件を変えない。元の回答と以前の根拠を保持し、新しい回答はD-47に従って別途人が確認する。
- **日付つきの確認：** 最後の指示編集後、既存の説明・評価テスト73件が11.04秒で成功。
  [最初の対象を絞った実行](../../evals/results/r8-p15-live-20261129-151439.json)はAPI接続エラーでモデルの返答がなく、変更していない定型要約を表示した。
  この試行は保持するが、モデルの回答が修正された証拠にはしない。
- **別の実AI結果：** [r8-p15-live-20261129-151612.json](../../evals/results/r8-p15-live-20261129-151612.json)を
  ボストン時間15:16:12〜15:16:37に実施。AI回答1件を表示し、破棄・定型文・フラグは0件。日付の不明点をhc-002に限定し、
  hc-005の日付と判定不能の結果を保った。渡した件数・時刻・大人の現金と1日券の運賃も保持した。
  内容確認では`correct`を提案するが正式な採点は空欄。記録した送信内容に期待する回答や確認メモは含めない。
  これは独立した対象を絞った確認であり、全20問の再実行や固定した記録への差し替えではない。作業中に稼働サーバーは再起動していない。
- **本文の変更：** 項目がないことと他の項目にすでにある事実の違いを一般的な規則として記し、シナリオ名や内部IDから日付を推測しないことも明記。承認件数の現状はplan.mdだけに置く。

### 2026-11-29 13:46:21.338 — 日付つき翌日確認をAIの説明から分ける（D-52）

- **問い：** 別の日には時刻表を調べ直す必要があるという説明を受け、住民がどう操作できるようにするか。
- **検討：** 日付を手で直す、自然言語の質問で再計算する、または対象日を示した明示的なボタンを用意する。
- **決定：** Alexは日付つきのボタンを選んだ。対象は判定した外出の日付の翌日で、コンピューターの現在日から推測しない。
  アプリは日付以外の条件を保ち、本人が押したときだけ決定的な計算を行う。質問やAIの回答では起動しない。
  これはAlexの明示的な選択の記録で、Takaの承認を推定しない。
- **境界：** D-52は画面操作を扱う。D-45/D-46では引き続き渡した結果だけをAIが説明し、操作ツール・自動再計算・代替時刻表の探索は追加しない。
  ボタンは、記録済みの回答の人による採点を変えず、固定した20問評価の根拠を差し替えない。
- **本文の変更：** 「この単位でやらないこと」に翌日確認のアプリ側の責務と説明層の境界を明記。実装の詳細は[画面の単位](midpoint-workspaces.md)に置く。

### 2026-11-29 13:43:40.400 — タクシーと参照外出の表現を調整（D-45/D-46）

- **問い：** p08でタクシー情報は「まだ」含まれていないと言い、p10では導入の参照外出の文から「架空」を省きつつ、別の場所でデータの性質を明示できるか。
- **検討：** 導入ごとにデータの説明を繰り返す、または希望された表現と別の見える表示を使い、出所や現実の移動かを聞かれたときは事実を答える。
- **実装：** 既存の住民・シナリオの指示を一般的に調整。タクシー情報がない場合、このバージョンにはまだ含まれていないと述べるが将来の対応は約束しない。
  担当者向けの導入は少数の参照外出と呼び、シナリオ画面の別の架空データ表示と、聞かれたら架空の出所を説明する規則を保つ。
  住民数・利用者数やタクシーの事実は作らない。D-45/D-46内の表現調整で、タクシーサービスや観測した移動を追加するものではない。
- **日付つきの確認：** [r8-wording-live-20261129-140100.json](../../evals/results/r8-wording-live-20261129-140100.json)は
  実AI回答2件を記録し、どちらも表示され、回答破棄・定型文・フラグは0件。実際に渡したDATAとの確認では希望の表現・実在する引用・裏付けのある不明点を確認し、
  両方に`correct`を提案した。提案は人の承認ではなく、この記録の正式な採点2件は空欄のまま。期待する回答や確認メモはモデルに送っていない。
- **根拠の境界：** この対象を絞った確認は別に残す。固定した20問記録の回答を差し替えず、全問評価の再実行ともせず、既存の人による承認5件を新しい回答に広げない。
- **本文の変更：** タクシーの表現規則を加え、シナリオの導入と別の表示を明記。

### 2026-11-29 11:31:28.299 — 予算で止まった5問だけを継続（D-47）

- **問い：** Parleyの予算更新後、最新の実AI回答15件から評価を続けられるか。
- **手順：** 可能。各問は独立した要求で、会話を共有しない。`r8-final-live-20261129-044808.json`のp01〜p15をそのまま保ち、
  予算エラーでモデルの返答がなかったp16〜p20だけを呼ぶ。呼出し前にコード・質問のハッシュと、実際のDATA・システム指示・質問が
  中断した実行と完全に同じであることを確認し、違えばこの継続を止める。
- **根拠：** 元の20行と5件のエラーを残し、新しい5回答を別に保存。完了した20問の記録は両段階、ファイルのハッシュ、各行の出典を示し、
  新しい一括実行ではなく予算中断からの継続と明記する。古い実行の良い答えを選んで混ぜない。
- **採点：** 人が20件の表示と捨てた生の出力を確認するまで正式な採点は空欄。同じ期待する回答の基準・モデル・D-47の人の確認を維持する。
- **本文の変更：** 根拠を黙って差し替えずに予算だけによる中断を続ける方法を明記。評価手順の選択で、新機能や合格条件の変更ではない。

### 2026-11-29 04:49:03.230 — 既存の回答形式で完全な引用パスを明示（D-45/D-46/D-49）

- **問い：** 2回目の全問再実行で、明日についての有用な回答がなぜ捨てられたか。
- **編集前の根拠：** `evals/results/r8-final-live-20261129-044142.json` のp06は、
  `outing.destinations.0.stop` を `destinations.0.stop` と引用した。日付に応じた正しい説明は捨てられ、
  安全な定型表示には元の評価基準にある「新しい日付で調べ直す」という案内がなかった。
  確認案では表示回答の不足とし、回答を控えたことだけで合格にはしない。
- **実装：** 3種類の説明で、ルートの接頭辞から始まる実在する完全なパスを明記。既存の検証契約の明確化であり、
  不正な引用の修復・受理、定型文の変更、期待値の追加、質問集合の変更はしない。
- **確認：** 編集前の不正な引用を保存し、編集後に既存の説明・評価テスト73件が通過。この2回目の実行を残し、
  承認済みの全問を別の一式で再実行する。人の採点前は正式な評価を空欄とし、成功した回答の切り貼りや失敗の削除はしない。
- **本文の変更：** 既存の根拠手順に完全な引用パスの指示を追記。

### 2026-11-29 04:42:02.867 — 渡した根拠と不確実性を照合して再評価（D-45/D-46/D-47/D-49）

- **問い：** 過去の採点を変えず、新しい評価でp16の不足を解消できるか。
- **編集前の根拠：** 独立したp16の実AI確認は引用と明確な限界を示した。最初の20問再実行
  `evals/results/r8-final-live-20261129-043236.json` は全回答を表示したが、意味内容の確認案ではp01が渡した予備経路を
  不明とし、p14が対象フィードの運行のない日に乗換で解決できる可能性を示した。コードの受理だけでは正しさは証明できない。
  運賃・識別子の言い方も限定が必要。この実行は正式な採点を空欄のまま保存する。
- **実装：** 既存の根拠に限定する指示を明確にし、計算や入力契約は変えない。不明点は渡した事実・理由・予備経路を尊重し、
  識別子から運行上の問題を推測しない。大人の現金・1日券の比較をすべての人の最安運賃とせず、集計に別の参照外出の理由を当てはめない。
  期待値・個別ケースの答え・代替時刻表の新機能は追加しない。
- **確認方法：** 編集前の実AIの問題を保存し、編集後に既存の説明・評価テスト73件が通過。承認済み20問を別名の一式として再実行し、
  成功した単発の答えを差し込まない。過去のハッシュと送信単位の根拠を保持し、D-47の人による採点を維持する。
  p17の旧メモは5件なので実際に渡す16件で照合し、p12も旧メモにあるだけの早い便の時刻を推測させない。
- **本文の変更：** 根拠の制約を明確にし、基準の状態の参照先をplan.mdに修正。

### 2026-11-27 17:47:43.963 — Alexが修正した定型文を受け入れる（D-45/D-46/D-49）

- **問い：** 修正した定型文は、未確認の回答と既存の計算を明確に区別できているか。
- **決定：** 表示した注意・計算の要約・引用・不確実性の文を確認し、Alexが「I approve D-50 and revised fallback」と明示。
  この動作の受け入れをp16の補足再生に記録する。新たな設計範囲や、再構成した各行への新しい採点ではない。
- **証拠の境界：** 元の20問と、正しい19・不足1・捏造0・誤り0の採点は変更しない。再生は偽クライアントの回帰確認であり、
  新しい実AI20問評価ではない。各行の表示・生の回答の採点は未設定のままとし、受け入れは本人の発言と時刻を別に記録する。
- **本文変更：** 追加の実装変更はなく、この承認の経緯を追加し、現状はREADMEから参照する。

### 2026-11-27 16:59:07 — 実AIの説明を計算済みの証拠に限定する（D-45/D-46/D-49）

- **問い：** 証拠に計算済みの事実としてない、地域の失敗割合の比較や「唯一の帰りの便」という主張をどう扱うか。
- **検討：** コードで統計を追加する、確認を緩める、または既存の「証拠だけ」の契約を明確にする。
- **実装：** 3つの指示に、統計の導出と裏付けのない唯一性の主張の禁止、質問への集中、関係する不足情報だけを挙げることを明記。
  エンジン・渡す証拠・事実の確認・定型文は変更せず、新たな範囲の判断は行わない。
- **本文変更：** 上記の指示の境界。過去の採点は保存し、READMEで対象を絞った回帰確認と新たな実AIの確認を区別する。

### 2026-11-27 16:42:20 — 答えられなかった質問の定型文を明確にする（D-45/D-46/D-49）

- **問い：** 11/25の評価のp16のようにモデルの答えを捨てた場合、定型の要約が質問への答えと誤解されないか。
- **考えたこと：** 一般的な要約だけを残すか、新しいシナリオを作ったり捨てた回答を採用したりせず、未確認の答えと既存の計算結果を明示的に分けるか。
- **実装：** 合意済みの定型文の契約に沿い、すべての失敗経路で、空白でない質問があれば言語に応じた注意文と不確実性の項目を加え、実在する要約の根拠だけを引用する。
  計算結果は変えず、生のエラーや捨てた回答は画面に出さない。合意した動作の明確化であり、新しい範囲の決定やAIによる人の承認の代行ではない。
- **証拠の扱い：** 過去の実行と採点を保存し、[p16の回帰再生](../../evals/results/r8-p16-fallback-replay-20261127-164143.json)を、モデルを呼ぶ評価や人の採点とは分ける。
  現在の結果と確認の残りはREADMEに記す。
- **本文の変更：** 定型文の動作と回帰確認、変更不可の基準、承認済みの問いの出典、評価の境界を明記。古いテスト件数と「20問の評価は対象外」という記載を削除。

### 2026-11-27 14:55 — D-47 を承認。20問は下書きのまま（Taka）

- **問い：** Taka は D-47 を承認するか。20問と正解例はこのままでよいか。
- **決めたこと：** どちらもよい（Taka、14:55、「1,2,3は承認で」）。D-47 は採用（Alex は11/26に合意）。問いのファイルは「2026-11-27 に Taka が見て、下書きのまま採用」とした。Taka は D-50 も承認した（Alex の承認は未記録）。
- **本文の変更：** なし。

### 2026-11-25 17:14 — 説明は今は変えない（Taka）

- **問い：** 計算した事実をもっと渡し、「分からないこと」を短くするか（17:11 の未決）。
- **決めたこと：** しない（Taka、17:14、「結構です」）。Taka の見方を言ったとおりに記録する：「わからないばかり答えてきて意味がないなと思う」。どれくらい有効かは、完成した画面を見ないとよくわからない。
- **本文の変更：** 採点した実行の段落。

### 2026-11-25 17:11 — 実行 1128 を採点。「分からない」が多すぎる（Claude Code、Taka の依頼）

- **問い：** Claude Code が20問を判定できないか（Taka、16:52）。そのあと Taka：「AIの説明がわかりませんばかりでAIを使う意味がない」（17:11）。
- **考えたこと：** Claude Code だけで判定する（同じ系統のモデルが自分の答えを採点するのは評価にならない）か、Claude Code が下書きし Taka が迷う問を決めるか。
- **決めたこと：** Claude Code が全問を理由つきで下書きし、Taka が迷う4問（p07、p09、p12 は correct、p16 は missing）も含めて下書きどおりで確認した。結果は correct 19、missing 1、invented 0、wrong 0。
- **未決：** Taka の指摘。20問の答えに「分からないこと」が71項目ある。多くはコードが知っているのに渡していないこと（遅れたときの到着時刻、帰りの最終便、乗り換えで少し間に合わない便、時間帯の時刻）か、同じ注意（遅れのデータがない）の繰り返し。計算した事実をもっと渡し、「分からないこと」を質問に関係するものに絞るかは Taka が決める。D-45 で渡すものが変わるので、記録表の行が要る。
- **本文の変更：** 採点した実行の段落。

### 2026-11-25 11:28 — 20問。AI に期待値が送られていた。「2時間」を 2:00 と読んでいた

- **問い：** 20問を流して見つかった2つの不具合と、Tier 3 の問いのセット。
- **見つかったこと：** (1) 住民の説明が外出のファイルを丸ごと送っていて、`expected`、`reference_check`、`about` も入っていた。AI は期待値と手での確認の理由を
  見ていた（p12 が「参考のメモ」を引いた）。これまでの住民向けの本物の呼び出しすべてに当てはまる（11/24 と、11:07・11:18・11:23 の実行）。(2) 確認が
  「2時間」を時刻 2:00 と読み、正しい答えを捨てた（p11、11:18）。
- **決めたこと（Claude Code。今ある決まりを守るための直しで、新しい選択ではない）：** 送る前に `input_only` でメタデータを取り除く（住民と基準）。「N時間」は
  時刻ではない。問いを10問足した（p11〜p20：住民4、担当者2、基準4）。評価の仕組みで基準の問いも流す。採点するのは 11:28 の実行。
- **本文の変更：** 評価の節（書き直した：問いの種類、`input_only`、採点する実行）。2つの不具合のテストは、直す前に書いて失敗を確かめた。前からのテスト1件を
  変えた：問いのセットに基準の種類が入ってよい。

### 2026-11-25 11:12 — 基準への担当者の質問（P2、D-49）

- **問い：** 担当者が基準について聞くとき、AI に何を渡し、答えをどう確かめるか。
- **考えたこと：** その場で計算した参照の外出か、担当者の画面が見せる保存した版つきの基準か。R9 のまとめを渡すか。
- **決めたこと（Claude Code の提案。Taka が承認した順番の中。細部はまだ承認なし）：** 保存した基準。求めれば R9 のまとめも。P1 の確認を共有し（`_check_planner`）、
  基準の ID と数を使う。だめなときはコードが書く要約。
- **本文の変更：** P2 の節を新しく作った。「やらないこと」から P2 を外した。テストは先に失敗を確かめた（import のエラー）。

### 2026-11-25 11:08 — 評価の仕組みと最初の10問（D-47）

- **問い：** コードの確認が、確かめられる事実はすでに止めている。そのうえで R8 を [P] 問でどう評価するか。
- **考えたこと：** コードで採点する（確かめられる事実だけで、作りからして止まっている）か、人が採点するか。表示したものだけ残すか、AI 自身の答えも残すか。
- **決めたこと（Claude Code の提案。承認はまだ）：** 答えはすべて人が採点する。AI 自身の答えも残し、捨てた割合を測り、何も隠さない。下書きの10問（住民8、担当者2。
  うち5問は分からないと言うべき問い）を Taka が見直す。説明の層は `ai_reply` も返す。
- **本文の変更：** 「評価」の節を新しく作った。「やらないこと」は20問と P2 だけにした。テストは先に失敗を確かめた（import のエラー、次に問いのファイルがない）。

### 2026-11-25 11:02 — 担当者向けの比較の説明（P1、D-46）

- **問い：** 担当者向けの AI は、シナリオ比較（Tier 2）をどう説明し、データから外れないようにどうするか。
- **考えたこと：** 担当者用の別のモジュールか、比較をデータにした同じ層か。別のコマンドか、`compare_scenario.py` に `--explain` を付けるか。既定の言語は
  英語か日本語か。
- **決めたこと（Claude Code の提案。Taka は進め方に「すすめて」と言った。細部はまだ承認なし）：** 同じ層と確認に、外出の件数と ID の確認を足す。だめなとき
  はコードが書く要約。今のコマンドに `--explain`。既定は住民と同じ日本語（安中の担当者）。`compare()` をエンジンに移し、コマンドと説明で共有する。最初の
  本物の呼び出しが「¥400」で捨てられたので、データの文の中の金額もデータとみなす。
- **本文の変更：** 目的、入力と出力、しくみ 5、テスト、やらないこと。テストは先に失敗を確かめた（import のエラー）。そのあとテスト1件を直した（作り物の
  結果に `classify` が読む `outward.leave_home` がなかった）。1件は既定が日本語なので英語を明示した。
 — 単位を作った。MIT の Parley、答えの確認（D-45）

- **問い：** どの AI を、いくらで使い、AI が事実を足さないようにどうするか。
- **考えたこと：** Claude API を直接（有料）。MIT の Parley（MIT が管理、大学院生は月 $30 の API クレジットが無料。リスクが低〜中のデータだけ）。説明書（Taka が
  貼った）：Anthropic Messages、OpenAI Chat Completions と Responses の形、Claude は Bedrock で動く。説明1回は Opus 5.5 で約 $0.014 で、無料枠に収まる。
- **決めたこと：** Parley、Claude Opus 5.5、`anthropic` を追加分として入れる、キーは各自 `.env` に置く（Taka、14:44〜15:18）。時刻・金額・分数・停留所名は
  すべてコードで確かめる。本人の質問にある事実は認める（最初の本物の質問で、12:00 を繰り返して捨てられたあとに足した）。Alex の合意は記録なし。
- **本文の変更：** 本文すべて（新しい単位）。テストはコードより先に書いたが、最初に失敗を確かめる実行を飛ばした（手落ち）。そのあとテスト1件を直した
  （データの後ろの指示まで JSON として読んでいた）。
