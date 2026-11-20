# Build Brief — proposed revision (変更案), for the Nov 20 meeting

> **Proposal, 2026-11-19, prepared by Claude Code at Taka's request. Not agreed.** This file is a proposal kept
> apart from [build-brief.md](build-brief.md), which stays in force until Taka and Alex both agree. Every value
> marked *(draft)* is a suggestion to change. If agreed, this replaces build-brief.md and this file is removed.
>
> **Revised 2026-11-20** after checking it against the SDM core course's definition of a requirement (EM.411
> Recitation 13, "Requirements", Oct 21, 2025): §1 now has the system context, a use case for each need and how well
> the need is met today; §2 adds an operational objective, operational requirements (OR), operational scenarios and
> measures of effectiveness (MOE), and the R's are rewritten in "shall" form, one function each, with a verification
> method.
>
> **Added later on Nov 20 (all open):** the communication tool and the change search for ODPT: N18, OR11–OR12,
> S4, M8–M9, R11c, R16–R20 and D-31–D-34, which reopen D-06 and D-29 for ODPT.

English first, Japanese below.

---

## Proposal: why and what to change

### The problems

1. **The documents disagree with each other and with what we decided.**
   - The result example in build-brief still uses `max_walk_min`, which no longer exists.
   - R2 and the Dec 3 target say "walking limits" and "checked walking connections". On Nov 18 at 17:51 we decided
     there is no walking limit in the class version. Both cannot be right.
2. **What the class version does and what the ODPT version does is not visible.** ODPT appears only in scattered
   notes (on-demand in "will not do", calculated walking in a side note, "no login" only in plan.md). The ODPT
   rules (free and public until Mar 12, 2027; the required datasets) are not written anywhere.
3. **Requirements are not linked to needs.** R1–R9 came from the proposal documents. No stakeholder or need is
   written down, so we cannot see which needs no requirement serves, or which requirements serve no need
   (accounts, the map and export are "cross-cutting" with no reason given).
4. **Decisions are scattered and have no status.** About 45 decision entries across 6 files, ordered by time,
   mixed with status reports and work notes. A replaced decision is linked only in prose. Who may decide what is
   not written, so one person's "decisions" went into the documents unchecked.
5. **The same thing is written in several places.** Current status appears in README, build-brief, plan and the
   unit docs; scope appears in both build-brief and plan.
6. **Units are named after the midpoint** (`midpoint-workspaces`, `midpoint-reference-checks`), so they go stale
   after Dec 3, while the older units are named after requirements.
7. **The R's are not written as requirements.** By the course definition a requirement is unambiguous, verifiable
   and necessary, and is written "The system shall …". R1–R9 are imperatives with no subject; R2, R3, R5 and R9 each
   hold several functions; R8 names its solution ("AI"); "2–3" and "limited follow-up questions" are ambiguous; and
   R5 and R8's "20-prompt evaluation" are ways of verifying, not things the system does. The layer between needs and
   R's, the operational (stakeholder) requirements, is missing, as are operational scenarios and measures of
   effectiveness.

### The changes

**A. No new files. One place per question.**

| Question | The only place |
|---|---|
| What works now? How do I run it? | README.md |
| What do we build, for whom, and why? Class or ODPT? | build-brief.md (this draft) |
| When, who, how many hours? | plan.md |
| How is each part built? | docs/units/ (design detail and detailed history) |
| What did we ask the AI? | docs/prompt-log.md (unchanged) |

**B. build-brief.md reads top to bottom:** context, stakeholders and needs (§1) → requirements (§2: operational
objective → operational requirements → scenarios and MOEs → system requirements, class and ODPT) → result shape and
data (§3) → units with tests and status (§4) → decision register (§5). There is no separate
"not doing" list: anything left out is a struck option, a constraint, a zero weight or a register row, with its
reason in the register.
Together, §1–§2 are a House of Quality (needs × requirements); §2 also holds the morphological matrix (function
requirements × ways of carrying them out, with the class and ODPT concepts marked), and the qualities and constraints
that narrow the options; §4 is the traceability from need to evidence.

**C. Rules, written into CLAUDE.md** so that Claude Code and Codex both follow them *(draft wording)*:

> - **One question, one place.** Use the table in build-brief.md §0. Do not write current status anywhere except
>   README.md.
> - **Decision register.** Every design or scope decision gets one row in build-brief.md §5: ID, question,
>   choice, status (open / accepted / superseded by D-xx), proposed by, approved by, date. Detailed history may
>   stay in the unit doc's Decision log, which names the ID. A decision without a row is not a decision. Wording
>   and process choices inside one document (for example, the video script) need no row.
> - **Who decides.** Inside a unit, its owner decides. Anything that changes build-brief.md needs both Taka and
>   Alex; the row records who proposed and who approved. An AI tool never marks a decision accepted on its own.
> - **End-of-session check.** Before finishing, the AI tool reports (1) status written outside README, and
>   (2) decisions made in the session without a register row.

**D. Other changes this needs**

- **CLAUDE.md:** add the rules above; the prompt-log rule stays, but "write it in the Decision log of the unit
  doc" becomes "add a register row, and put the detail in the unit doc".
- **plan.md:** keep only the schedule, owners, hours and "still to confirm". Move the Dec 3 target list into §2
  and §4 here, and "what we show" and status notes into README.
- **README.md:** becomes the only place for current status.
- **docs/units/:** after Dec 3, rename `midpoint-workspaces` and `midpoint-reference-checks` to function names
  (for example `workspaces`, `reference-set`).
- **Old Decision log entries stay as they are** (never rewritten); the register only points to them.

**E. To decide on Nov 20**

1. This structure and the rules in C.
2. §1: the stakeholders, the needs, and the weights.
3. §2: the function / quality / constraint types, splitting R3, withdrawing R13, whether to adopt the candidates
   R10–R15, and the class/ODPT columns.
4. D-08 vs the Dec 3 target: walking limits in the class version or not.
5. D-26–D-28: several destinations in ODPT; estimating residents affected in ODPT; whether to serve visitors.
6. §2: the operational objective, OR1–OR10 and their priorities, the three scenarios, the MOEs, and the open numbers
   in the R's ([N], [M], [k], [P]).
7. The communication tool and change search for ODPT (added Nov 20): N18, OR11–OR12, S4, M8–M9, R11c, R16–R20 and
   D-31–D-34, and the open numbers [k] and [s].

---

## §0. Where things go

See the table in Proposal A. This section stays in the final document as the reference for the rule.

## §1. Context, stakeholders and needs

**System context.** The system of interest checks whether a planned same-day outing in Annaka City, Gunma, works by
the published timetable of the city's fixed-route buses (An-bus; 4 routes are in the GTFS feed, §3). Inside the
boundary: the timetable data, the check, the result and its explanation, and the planner's comparison of timetable
changes. Outside: running buses, bookings, rail, and taxis. The ODPT version adds on-demand service if its data
exist. Population, trends and a typical day in Annaka are **not yet written** (open; public statistics only).

Evidence comes from public documents only; we have not interviewed residents or officials. "Assumption" means
we have no evidence yet. The use cases are illustrative and fictional. "Met today" is our assessment of existing
means (the city's timetables, route-search services); "not assessed" means we have not checked. Weights are 0–5
*(draft)*: the class version is judged by the professor, the ODPT version by the challenge judges, so the weights
differ. A need marked **must** is pass or fail: it is never traded off against the others, whatever the score.

| ID | Stakeholder | Use case (fictional) | Need (solution-neutral) | Met today | Evidence | Class wt | ODPT wt |
|---|---|---|---|---|---|---|---|
| N1 | Resident who no longer drives | Wants to shop near the station in the morning and be home by lunch | Know whether I can go, do the errand and get home the same day | Partly: the city publishes a timetable per route; going and coming back must be combined by hand. Whether route-search services include An-bus: not assessed | Statistics Bureau: nearly half of older people without a licence find getting around inconvenient, especially to hospital ([r4_case07](https://www.stat.go.jp/dstart/case/pdf/r4/r4_case07.pdf); year of the original survey not confirmed). Daisen City shared-taxi survey, free answers: if the hospital is busy they miss the 11:00 return trip; no bus back until 12:00 ([PDF](https://www.city.daisen.lg.jp/uploads/contents/archive_0000001524_00/03_H30_noriai.pdf)) | 5 | 5 |
| N2 | Resident | Has a 10:00 clinic appointment of about an hour | Keep a fixed appointment (for example a clinic) | Low: nothing links the return trip to when the appointment ends (our assessment) | Daisen City free answers above (return depends on when the hospital visit ends) | 4 | 4 |
| N3 | Resident | Wants to know the fare before deciding to go | Know what the outing costs | Partly: the An-bus fare is published; the total for an outing is added up by hand | Cabinet Office R3: replacing a car with taxis costs about ¥0.5–2.29 million a year in depopulated areas (model estimate) ([PDF](https://www8.cao.go.jp/koutu/chou-ken/r03/kourei/pdf/file1.pdf)). Against: in Daisen City only 4.1% asked for lower fares. So cost is an axis, not the main claim | 3 | 3 |
| N4 | Resident | Can walk about 10 minutes, and only wants plans within that | Walk only as far as I can | Not assessed | MLIT 2026 policy on transport gaps lists "housing estates with many slopes within 300 m of a stop" as an example ([PDF](https://www.mlit.go.jp/sogoseisaku/transport/content/002005747.pdf)) | 3 | 4 |
| N5 | Resident, family, helper | A family member living elsewhere checks a parent's clinic trip for them | Use it without app skills, or with someone helping | Not assessed | Assumption | 2 | 5 |
| N6 | Resident | No bus fits; wants to know whether another time or on-demand would | Know what else could work when the bus does not (another time, on-demand) | Not assessed (whether Annaka's on-demand service publishes data: to check Dec 4) | Obama City R4: 60% of on-demand users want better operating days and times ([PDF](https://www1.city.obama.fukui.jp/kurashi/kokyokotsu/osirasenado/p006143_d/fil/siryou1.pdf)); otherwise assumption | 2 | 4 |
| N7 | Town transport planner | The town's only transport officer wants to know why residents of one district cannot reach the clinic | Know which condition stops outings, without GIS skills | Low: some indicators need GIS software (evidence) | MLIT planning handbook is written for bodies with "one or no dedicated staff" ([page](https://www.mlit.go.jp/sogoseisaku/transport/sosei_transport_tk_000058.html)); Kyushu evaluation guide: some indicators "cannot be calculated without GIS software" ([PDF](https://wwwtb.mlit.go.jp/kyushu/content/R4_hyouka.pdf)) | 5 | 4 |
| N8 | Planner, council | Before a council meeting, wants to see which outings a proposed cut would break | See who a timetable change helps and who it harms | Low: in Gotsu City the harm was found only after residents asked (evidence) | MIC R4 survey: in Gotsu City a cut moved the return trip to 13:00 and was changed to 14:00 after residents asked ([PDF](https://www.soumu.go.jp/main_content/000789182.pdf)) | 5 | 4 |
| N9 | Everyone | Anyone reading a result wants to know which timetable it came from | Be able to trust that a result reflects the published timetable | Not assessed | Project rule ("code calculates; AI explains") | 5 | 5 |
| N10 | Resident | Saves outings and does not want staff or neighbours to see them | Keep my outings private | Not applicable (no current means stores outings) | Project rule (no real personal data) | 4 | 3 |
| N11 | Professor (1.125) | Runs the build from the README and reads why it was built this way | A working, polished build; engineering decisions explained; reproducible from the README | Not applicable | The professor's final requirements (plan.md) | 5 | 0 |
| N12 | ODPT judges | Score the entry | Criterion ①: contribution to solving a social problem | Not applicable | [challenge2026.odpt.org](https://challenge2026.odpt.org/) | 1 | 5 |
| N13 | ODPT judges | Score the entry | Criterion ②: impact of using open data | Not applicable | same | 1 | 5 |
| N14 | ODPT judges | Score the entry | Criterion ③: technical completeness | Not applicable | same | 1 | 4 |
| N15 | ODPT judges | Score the entry | Criterion ④: UI/UX completeness | Not applicable | same | 1 | 5 |
| N16 | Visitor (including from abroad) | Wants to reach a sight in Annaka from the station | Reach places without a car | Not assessed | Japan Tourism Agency R7 survey: using transport is among visitors' top problems ([PDF](https://www.mlit.go.jp/kankocho/content/001998584.pdf)) | 0 | 2 |
| N17 | ODPT organiser (challenge office) | Checks the entry against the rules | The entry conditions: use the target datasets (Public Transportation Open Data Center or GTFS Data Repository); keep the app free and public during the contest period (to Mar 12, 2027); submit through the developer site within the period; follow the API terms | Not applicable | [challenge2026.odpt.org](https://challenge2026.odpt.org/) entry rules | 0 | 5 (**must**) |
| N18 | Resident | The return bus was moved and a clinic visit no longer works; the resident wants the town to know | Let the town know about outings that do not work | Low: views are gathered through surveys and councils (how often in Annaka: not checked); in Gotsu City the timetable was fixed only after residents asked (evidence) | MIC R4 survey, Gotsu City, as N8 ([PDF](https://www.soumu.go.jp/main_content/000789182.pdf)). Whether residents would use an app for this: no evidence (assumption) | 1 | 4 |

N12–N15 and N17 are not user needs: they are how the evaluators judge. They are served through the OR's and the
MOEs, and N17 becomes constraints (R1, R11a, R11b).

## §2. Requirements

Four layers, each traced to the one above: the **operational objective** → **operational requirements (OR)**, what
the stakeholders must be able to do → **operational scenarios and MOEs**, how we judge it works → **system
requirements (R)**, what the system shall do. Every requirement is written "The system shall …" (or "The project
shall …" for a process), one function each. **Shall** means required; *should* means wanted; *may* means optional.
Values in square brackets are open numbers to agree.

### 2.1 Operational objective

Let residents who no longer drive, and the planners who serve them, know before they act whether a same-day
outing works by the published timetable, and if it does not, why.

### 2.2 Operational requirements

Priority *(draft)*: **must** = needed for the class version on Dec 3; **should** = class if time allows; **ODPT** =
for the ODPT version. The rationale comes from the §1 weights: the class version is judged on N1, N2, N7, N8, N9 and
N11 (weight 5 or 4); N5 and N6 weigh 4–5 only for ODPT.

| # | Operational requirement | Needs | Priority | Rationale |
|---|---|---|---|---|
| OR1 | When a resident states an outing with an activity time and a return deadline, the system shall tell the resident, before departure, whether the outing can be completed the same day by the published timetable. | N1, N2 | must | The core need; highest weight in both versions |
| OR2 | When an outing cannot be completed, the system shall tell the user the condition that prevents it. | N1, N7 | must | Planners need the reason, not just "no" (N7, weight 5) |
| OR3 | The system shall tell the resident the cost of the outing, or that the cost is unknown. | N3 | should | Weight 3; cost is an axis, not the main claim |
| OR4 | The system shall take into account how long the resident walks at each end of the outing. | N4 | must | Without it, results are wrong for people who walk slowly; already built (D-09) |
| OR5 | The system shall let a helper check an outing on the resident's behalf. | N5 | ODPT | Weight 2 in class, 5 in ODPT (criterion ④ UI/UX) |
| OR6 | When an outing cannot be completed by fixed-route bus, the system shall tell the user whether another time or on-demand service could work. | N6 | ODPT | Depends on on-demand data (check Dec 4) |
| OR7 | Before a timetable change is decided, the system shall show the planner which outings the change makes possible and which it makes impossible. | N8, N7 | must | The planner use case; weight 5 in class |
| OR8 | The system shall show, with every answer, the data and assumptions the answer was derived from. | N9 | must | Trust; project rule; weight 5 in both |
| OR9 | The system shall not reveal one resident's outings to any other person. | N10 | must | Privacy; a constraint, never traded off |
| OR10 | The system shall be reproducible by a third person from its published instructions. | N11, N14 | must | The professor's requirement; ODPT criterion ③ |
| OR11 | When an outing cannot be completed, the system shall let the resident tell the planner about it. | N18, N7 | ODPT | Gives the planner failing outings as they happen; a demo only in the public version (R11c) |
| OR12 | The system shall show the planner which timetable changes, within stated operating limits, would make the most failing outings work. | N8, N12, N14 | ODPT | Moves from "check" to "how to fix"; ODPT criteria ① and ③ |

OR11–OR12 were added on Nov 20 for ODPT. The course assignment's limit of ten operational requirements was a limit
for the assignment, not a rule.

N12 (social impact) and N13 (open-data impact) are served by OR1, OR2 and OR7 together and judged through the
MOEs. N16 (visitors) has no OR: D-28 is open.

### 2.3 Operational scenarios

| # | Scenario | Actor and trigger | Steps and system behaviour | End state | OR | Test cases |
|---|---|---|---|---|---|---|
| S1 | Clinic visit | A resident who no longer drives, the evening before a 10:00 appointment | Enters start stop, clinic stop, date, appointment and duration, return deadline, walking minutes at each end → the system finds the outward and return journeys → shows the status, the times, the fare or "unknown", and the data and assumptions | The resident knows whether to go by bus, and if not, why | OR1–OR4, OR8 | hc-001, hc-002 (shopping, D-04); clinic cases to add |
| S2 | Helper checks for a parent | A family member living elsewhere, on the phone with the resident | Enters the outing for the resident → gets the same result in plain language → if no bus fits, sees whether another time or on-demand could work | The helper can tell the resident what to do | OR5, OR6, OR1, OR8 | ODPT; none yet |
| S3 | Planner checks a proposed cut | The town's transport officer, before a council meeting | Chooses a predefined timetable change (for example, the return trip moves from 14:00 to 13:00, as in Gotsu City) → the system rechecks the reference outings against the stored baseline → shows improved, worsened, unchanged and unresolved, with the failing condition | The officer can show the council which outings the cut breaks | OR7, OR2, OR8 | R6 scenarios; none yet |
| S4 | Report and fix (demo) | A resident whose outing fails; then the planner | The resident presses "Tell the town" → the system shows the report it would send (outing, failing condition, data version, optional age band and purpose) and states that it is a demo: nothing is sent or saved → the planner opens the bundled fictional reports, grouped by area, time band, purpose and age band → asks for the best [k] trip shifts → sees which reports they resolve, which working outings they break, and the operating assumptions → applies them as an R6 change | The planner can show which changes would resolve the most reported outings, by the published timetable and the stated assumptions | OR11, OR12, OR7, OR8 | ODPT; none yet |

The four differ by user (resident, helper, planner), by mode (one outing, a set of outings, or a search for changes)
and by version (S1 and S3 class, S2 and S4 ODPT).

### 2.4 Measures of effectiveness (MOE)

| # | MOE | Unit | Target *(draft)* | Traces to | How it is measured | Class | ODPT |
|---|---|---|---|---|---|---|---|
| M1 | Agreement of the status and reason with hand-checked outings, held-out cases only | % of cases | 100 | OR1, OR2 | `test_reference_outings` on the held-out set | Yes | Yes |
| M2 | Share of reference outings that end "unable to determine" | % of cases | Reported, not targeted | OR1, OR8 | Count over the reference set | Yes | Yes |
| M3 | Share of results that show source, data date and assumptions | % of results | 100 | OR8 | Test over all results | Yes | Yes |
| M4 | Agreement of improved / worsened / unchanged / unresolved with a hand check, per timetable change | % of cases | 100 | OR7 | Hand-check the reference set for each change | Yes | Yes |
| M5 | Share of fares reported as unknown | % of journeys | Reported, not targeted | OR3 | Count over the reference set | If R3c is built | Yes |
| M6 | Time for a first-time user, or a helper, to get a result for one outing | minutes | [open] | OR1, OR5 | Timed with proxy testers | Not measured (stated as a limit) | Yes |
| M7 | A third person reproduces the results from the README | pass / fail, and minutes | pass | OR10 | Someone outside the team follows the README | Yes | Yes |
| M8 | Share of the fictional failing reports that the selected changes resolve, and the number of working outings they break | % of reports; count | Reported; compared with the best set found by exhaustive search for small [k] | OR12 | Run the selection on the fictional set and compare with exhaustive search | No | Yes |
| M9 | Share of report screens that state they are a demo and that nothing is sent or saved | % of screens | 100 | OR11 (R11c) | Test | No | Yes |

**Using the MOEs to compare concepts.** M1–M4 are measured on the same reference set for each concept from the
morphological matrix. For example, R3a option A (direct buses only) against option B (one transfer each way):
compare how many reference outings work, and M2. M6 is the measure that separates the ODPT concept (helper form,
Japanese screens) from the class concept.

**What the MOEs do not capture.** Whether residents actually go out more, and how many residents a change affects
(D-27). Both need data we do not have. M8 is measured on fictional reports, so it shows that the method works, not
what Annaka needs.

### 2.5 System requirements

Each requirement has a **type**. A **function** says what the system does; functions are the rows of the
morphological matrix. A **quality or constraint** says how well, or under what condition; it does not become a row,
it narrows the options. A **process** requirement is on the project, not the system. **R1–R9 are the current
requirements, rewritten; R10–R15 are candidates *(draft)*.** R3 is split into R3a–R3c, R4 into R4a–R4b, R5 into
R5a–R5b, R8 into R8a–R8c, R9 into R9a–R9b, R11 into R11a–R11b and R15 into R15a–R15b, one function each. R13
(calculated walking) is withdrawn: it is an option of R3b, not a requirement. **Verified by:** T = test, D =
demonstration, I = inspection, A = analysis.

| # | Type | Requirement | Traces to | Verified by | Class (Dec 3) | ODPT (Jan 11) |
|---|---|---|---|---|---|---|
| R1 | Function | The system shall import the selected fixed-route timetables together with their source, retrieval date and service-validity dates. | OR8; N9, N13, N17 | T | An-bus GTFS, 4 routes | Same, plus GTFS-Flex if R12 |
| R2 | Function | The system shall accept one outing consisting of a start stop, a destination stop, a date, an activity window or an appointment time with its duration, a return deadline, walking minutes at each end, a transfer limit and a budget. | OR1, OR3, OR4; N1–N5 | T | Yes, one destination (D-26). Walking limit: **open (D-08 vs Dec 3 target)** | Several destinations: open (D-26) |
| R3a | Function | When an outing is checked, the system shall find an outward journey that arrives before the activity starts and a return journey that leaves after it ends and arrives before the return deadline, with at most one transfer in each direction. | OR1; N1, N2, N11, N12, N14 | T | Yes | Yes |
| R3b | Function | The system shall add the given walking minutes at the home side and at the destination side to both journeys. | OR4; N4, N1 | T | Yes (given minutes, D-09) | Calculated if HokoNavi covers Annaka |
| R3c | Function | The system shall report each journey's fare from the published fares, or report the fare as unknown where none is published. | OR3; N3 | T | Should | Open |
| R4a | Function | The system shall return exactly one status for each outing: works by the published timetable, no suitable journey, or unable to determine. | OR1; N1, N9, N12 | T | Yes | Adds `potentially_works_with_on_demand` (R12) |
| R4b | Function | When the status is not "works by the published timetable", the system shall state the first condition that fails. | OR2; N1, N7 | T | Yes (D-10) | Open (all reasons?) |
| R5a | Process | The project shall verify the engine against [N] hand-checked reference outings, [M] of which are held out until the engine is frozen. | OR10; N9, N11, N14 | I | [N] = 20–30 working target; 15 with 5 held out proposed for Nov 20 | Same set, rechecked against the timetable at submission |
| R5b | Function | The system shall store the results of the reference outings as a versioned baseline. | OR7; N7, N8 | T | Yes | Yes |
| R6 | Function | When the planner applies a predefined timetable change, the system shall classify each reference outing as improved, worsened, unchanged or unresolved compared with the baseline. | OR7; N8, N7, N12 | T | At least 2 changes | Yes |
| R7 | Quality | The system shall show, with every result, the assumptions used, the data source, the retrieval date and the service-validity dates. | OR8; N9, N14 | T | Yes | Yes |
| R8a | Function | The system shall explain each result in plain language, citing the data it used or stating what is uncertain. | OR2, OR8; N1, N5, N9 | A ([P] prompts) | Yes | Open |
| R8b | Quality | When the explanation is unavailable, the system shall still show the result and its reason. | OR1; N9 | T | Yes | Yes |
| R8c | Function | The system shall answer follow-up questions about a result using only that result and its cited data. | OR8; N5, N9 | A ([P] prompts) | Yes | Open |
| R9a | Function | The system shall show the planner counts of checks from fictional resident submissions, grouped by area, time band and activity type, labelled as checks and not as residents. | OR7; N7, N8 | D | Yes | Yes, on the bundled fictional reports, adding an age band (D-34) |
| R9b | Constraint | The system shall not show the planner a group of fewer than [k] checks. | OR9; N10 | T | Yes | Open |
| R10 | Quality | *(candidate)* The system shall let a helper complete an outing check on the resident's behalf. | OR5; N5, N15 | D (proxy testers) | Optional | Yes |
| R11a | Constraint | *(candidate)* The system shall be available to anyone, free of charge and without login, until Mar 12, 2027. | N17 (must) | I | No | **Required** |
| R11b | Constraint | *(candidate)* The public system shall not store users' outings. | OR9; N10, N17 | I | No | **Required** |
| R11c | Constraint | *(candidate)* The public system shall neither send nor store what is entered in the report action, and shall state on that screen that it is a demo that does not reach the town. | OR11, OR9; N10, N17 | T | No | **Required** if R16 is built |
| R12 | Function | *(candidate)* Where on-demand (GTFS-Flex) data for Annaka exist, the system shall report whether an outing could be completed with on-demand service, without stating that a booking is available. | OR6; N6, N13, N17, N12 | T | No | If the data exist (check Dec 4) |
| R13 | — | *Withdrawn: calculated walking is option C of R3b* | — | — | — | — |
| R14 | Constraint | *(candidate)* The system shall show a resident's saved outings only to that resident. | OR9; N10, N11 | T | Yes | Yes (met by R11b) |
| R15a | Function | *(candidate)* The system shall show the planner the reference outings and their statuses on a map. | OR7; N7, N8, N15 | D | Yes | Yes |
| R15b | Function | *(candidate)* The system shall let the planner export results together with their data version. | OR8; N8, N13 | T | Should | Yes |
| R16 | Function | *(candidate)* When a resident chooses to report an outing that cannot be completed, the system shall produce a report with the outing, the failing condition, the data version, and an optional age band and purpose. | OR11; N18, N7 | T | No (next stage) | Yes, as a demo (R11c) |
| R17 | Function | *(candidate)* Given a set of failing outings and a limit of [k] trip shifts of at most [s] minutes each, the system shall select the shifts that make the largest number of those outings work by the published timetable. | OR12; N8, N12, N14 | T (against exhaustive search for small [k]) | No | Yes (D-32) |
| R18 | Function | *(candidate)* With each selected set of changes, the system shall show the outings it resolves, the working outings it breaks, and the operating assumptions used. | OR12, OR8; N8, N9 | T | No | Yes |
| R19 | Process | *(candidate)* The project shall generate the fictional reports by a documented procedure based on public sources. | OR12; N9, N13 | I | No | Yes |
| R20 | Constraint | *(candidate)* The system shall label every screen that shows fictional reports as a demonstration on fictional data. | OR8; N9 | T | Yes (R9a) | Yes |

**Trace check.** Every OR has at least one R (OR1: R2, R3a, R4a, R8b · OR2: R4b, R8a · OR3: R2, R3c · OR4: R2, R3b ·
OR5: R10 · OR6: R12 · OR7: R5b, R6, R9a, R15a · OR8: R1, R7, R8a, R8c, R15b · OR9: R9b, R11b, R14 · OR10: R5a and the
README unit · OR11: R16, R11c · OR12: R17, R18, R19). Every R traces to an OR, except R11a, which comes straight from N17 (a constraint). A test in code
should check this once agreed.

### 2.6 Morphological matrix, qualities and constraints, House of Quality

**Morphological matrix** *(draft)*. Rows are the function requirements; columns are different ways of carrying
them out. One option per row gives one concept: the class version and the ODPT version are two concepts from the
same matrix. Options struck out are ruled out by a register decision or by a constraint, and are listed only to show they
were considered. Why an option was chosen goes in the decision register (§5).

| Function | Option A | Option B | Option C | Class | ODPT |
|---|---|---|---|---|---|
| R1 Get the timetable | Import GTFS files | Read the ODPT API live | Enter by hand | A | A |
| R2 Take the outing | Free text | Form with a stop list | Form a helper fills in with the resident | B | B + C |
| R2 Destinations per outing | One | Several, in order | — | A (D-26) | open (D-26) |
| R3a Find journeys | Direct buses only | Up to 1 transfer each way | General journey planner (for example OpenTripPlanner) | B (A today) | B |
| R3b Account for walking | None | Given minutes, home side and destination side | Calculated from locations (HokoNavi) | B (D-09) | C if HokoNavi covers Annaka, else B |
| R3c Work out the fare | ~~Not shown~~ | Published flat fare (An-bus ¥300) | Fare table in the data | open | open |
| R4 Give the result | First failing reason only | Every failing reason | — | A (D-10) | open |
| R6 Compare timetable changes | Predefined changes on copies of the baseline | Changes the planner enters | Search for the changes that fix the most failing outings (R17; D-32 open) | A | A or B; C if D-32 is accepted |
| R6 Report the effect of a change | Change in the number of test outings and checks that work | + Estimated change in residents who could make the trip (needs a population model) | — | A | open (D-27) |
| R8 Explain the result | Fixed sentence from the reason code | Fixed sentence + grounded AI with citations | ~~Free AI answer~~ (R7) | B | A or B (open) |
| R9 Group resident checks | Counts by coarse group | Counts by group on the map | ~~Individual records~~ (R14) | open | open |
| R12 Cover on-demand | None | Say whether on-demand could work | ~~Book a ride~~ (D-30) | A | B if the data exists |
| R15 Show the planner | Table | Map and table | Map, table and evidence export | C | C |
| R16 Report an outing | None | A report the resident copies or prints and sends through the town's own channels | "Tell the town" in the app, as a demo that sends and stores nothing (R11c) | A | C (B open) |
| R17 Choose changes | Greedy: add the shift that fixes the most, repeat | Exhaustive search over all sets of up to [k] shifts | Integer programming (needs a solver library) | — | A, checked against B for small [k] |
| R17 What may change | Shift existing trips by up to [s] minutes | + Add one trip | + Change a route | — | A (B later) |

**Qualities and constraints, and how each version meets them:**

| Requirement | What it rules out or forces | Class | ODPT |
|---|---|---|---|
| R5a Verification (process) | Every option must be testable against hand-checked outings | [N] cases, [M] held out | Recheck at submission |
| R7 Results show sources | Rules out answers that cannot cite their source (R8 option C) | Yes | Yes |
| R10 Easy or assisted use | Forces the helper form (R2-C) and plain, large text | English screens with a romaji switch (D-13) | Japanese screens |
| R11 Free and public | Rules out a local-only demo and accounts | — (local demo) | Public website; no login (D-17); nothing stored |
| R14 Private outings | Rules out showing individual records (R9 option C) | Fictional accounts, checked on the server (D-17) | Met by storing nothing (R11) |
| R11c Report is a demo | Rules out sending or storing reports in the public version (R16 option C becomes a demo) | — | Demo screen; nothing sent or saved |
| R20 Fictional data labelled | Forces a label on every screen that shows fictional reports | R9a screen | R9a, R16 and R17 screens |

**House of Quality** *(draft)*. ◎ = 9, ○ = 3, △ = 1. Score = sum of weight × strength. Computed, not hand-added.
The columns were computed before the split in 2.5: R4 stands for R4a–R4b, R5 for R5a–R5b, R8 for R8a–R8c, R9 for
R9a–R9b, R11 for R11a–R11b and R15 for R15a–R15b. To be recomputed per sub-requirement once 2.5 is agreed.
N18, R11c and R16–R20 (added Nov 20) are not scored yet.

| Need | Class wt | ODPT wt | R1 | R2 | R3a | R3b | R3c | R4 | R5 | R6 | R7 | R8 | R9 | R10 | R11 | R12 | R14 | R15 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| N1 | 5 | 5 |  | ○ | ◎ | ○ |  | ◎ |  |  |  | ○ |  | ○ |  | ○ |  |  |
| N2 | 4 | 4 |  | ◎ | ◎ |  |  |  |  |  |  |  |  |  |  |  |  |  |
| N3 | 3 | 3 |  | ○ |  |  | ◎ |  |  |  |  |  |  |  |  |  |  |  |
| N4 | 3 | 4 |  | ○ |  | ◎ |  |  |  |  |  |  |  |  |  |  |  |  |
| N5 | 2 | 5 |  | ○ |  |  |  | ○ |  |  |  | ○ |  | ◎ |  |  |  |  |
| N6 | 2 | 4 |  |  |  |  |  |  |  |  |  |  |  |  |  | ◎ |  |  |
| N7 | 5 | 4 |  |  |  |  |  | ◎ | ○ | ○ |  |  | ○ |  |  |  |  | ◎ |
| N8 | 5 | 4 |  |  |  |  |  |  |  | ◎ |  |  | ○ |  |  |  |  | ○ |
| N9 | 5 | 5 | ◎ |  |  |  |  | ○ | ◎ |  | ◎ | △ |  |  |  |  |  |  |
| N10 | 4 | 3 |  |  |  |  |  |  |  |  |  |  | ○ |  | ○ |  | ◎ |  |
| N11 | 5 | 0 | ○ |  | ◎ | ○ | ○ |  | ◎ | ○ | ○ | ○ |  |  |  |  | ○ |  |
| N12 | 1 | 5 |  |  | ◎ |  |  | ○ |  | ◎ |  |  |  |  | ○ | ○ |  |  |
| N13 | 1 | 5 | ◎ |  |  | ○ |  |  |  |  |  |  |  |  | ○ | ◎ |  | ○ |
| N14 | 1 | 4 | ○ |  | ◎ |  |  |  | ◎ |  | ○ |  |  |  |  |  |  |  |
| N15 | 1 | 5 |  |  |  |  |  |  |  |  |  | ○ |  | ◎ | ○ |  |  | ○ |
| N16 | 0 | 2 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| N17 | 0 | 5 | ◎ |  |  |  |  |  |  |  |  |  |  |  | ◎ | ○ |  |  |
| **Class score** | | | 72 | 75 | 144 | 60 | 42 | 114 | 114 | 84 | 63 | 44 | 42 | 42 | 21 | 45 | 51 | 66 |
| **ODPT score** | | | 147 | 87 | 162 | 66 | 27 | 126 | 93 | 93 | 57 | 50 | 33 | 105 | 99 | 126 | 27 | 78 |

**What the draft matrix suggests** (to test on Nov 20, not conclusions):

- **Class priorities:** R3a (journeys), then R4 and R5, then R6. **ODPT priorities:** R3a, then R1 (it carries the
  target-data condition), R4 and R12 (on-demand), then R10 (easy use).
- **Low in both:** R8 (AI) and R9 (grouped checks). If hours run short, these are the first to discuss.
- **R11 and R1 serve N17, a must:** they are required for ODPT whatever their score.
- **R14 (privacy) scores low because the class version meets it with fictional data;** it is still a constraint.
- **Gap:** N16 (visitors) has no requirement: decided in D-28. Splitting R3 gave N3 (cost) a strong
  link (R3c).

## §3. Result shape and data

**Result shape** — the format the engine and the screens share. Example (fictional):

```json
{
  "outing_id": "demo-001",
  "status": "no_suitable_journey",
  "reason_code": "return_after_last_departure",
  "reason": "The stop is reached at 11:35, but the last suitable return bus leaves at 11:20.",
  "outward": { "trip_id": "...", "leave_home": "09:05", "depart": "09:10", "arrive": "09:30" },
  "activity": { "start": "09:35", "end": "11:30" },
  "return": null,
  "assumptions": { "walk_home_min": 5, "walk_dest_min": 5, "max_transfers": 0 },
  "data_version": "sample"
}
```

`status` is `works_by_timetable`, `no_suitable_journey` or `unable_to_determine`; ODPT adds
`potentially_works_with_on_demand` (R12). The engine reports only the first failing reason (D-10).

**Data**

| Data | Source | Licence | Notes |
|---|---|---|---|
| Annaka City route bus (An-bus) GTFS | GTFS Data Repository, `annakacity/annakashi-rosenbus` | CC BY 4.0 | 4 routes (KS, LL, RL, MS). Feed: "2026/03/02 revision", valid 2026-05-15 to 2027-03-31; city PDF timetable "as of 2026-06-01" (D-24). No service on Sundays, public holidays or Dec 30–Jan 3. The Annaka Station–City Hall and Usui lines are not included. |
| *(ODPT, if R12)* Anna-car GTFS-Flex | to check | to check | Does it exist for Annaka? |
| *(ODPT, if R3b option C)* HokoNavi | to check | to check | Does it cover Annaka? |
| *(ODPT, R16–R19)* Fictional resident reports | Generated by us (R19) | Ours; fictional | Labelled on every screen (R20); no real personal data |

Not used: JR East data on ODPT (Challenge-only licence; may not cover the Shinetsu Line).

## §4. Units

A unit is a piece we build and check on its own. An R says what the system must do; a unit is how we build it.

| Unit | R | Tests and evidence | Status (Nov 19) | Owner | Detail |
|---|---|---|---|---|---|
| Repository, README, AI tool instructions | — | Another person runs it from the README | In progress | Alex | README |
| Timetable import | R1, R7 | `test_gtfs_import`, `test_fetch_gtfs` | Done for An-bus | Taka | units/r1-gtfs-import.md |
| Journey engine | R2, R3a–R3c, R4 | `test_journey`, `test_check_outing`; hc-001, hc-002 hand-checked | Direct buses and given walking done; transfers, fares, appointments not started | Taka | units/r3-journey-check.md |
| Reference outing set and baseline | R5 | `test_reference_outings`, `test_baseline`; 2 of 5 hand-checked | 5 cases; target 20–30 with a held-out subset | Both | units/midpoint-reference-checks.md |
| Resident and planner workspaces, result card | R2, R4, R7, R10, R15 | `test_web`, `test_midpoint_web`, `test_map` | Midpoint version done; export not started | Alex | units/midpoint-workspaces.md |
| Accounts and permissions | R14 | `test_access`, `test_web_security` | Done (fictional, local) | Alex | units/midpoint-workspaces.md |
| Scenario comparison | R6 | — | Not started | To assign | — |
| Grounded AI explanation and evaluation | R8 | 20-prompt evaluation | Not started | To assign | — |
| Grouped fictional resident checks | R9 | — | Not started | To assign | — |
| ODPT public version | R11 (R10, R12, R3b option C) | — | Not started | To assign | — |
| Report and change search (ODPT) | R11c, R16–R20 | — | Not started | To assign | — |

## §5. Decision register

Status: **open**, **accepted**, **superseded by D-xx**. "Proposed / approved" records who; *not recorded* means
the record does not show the other person's agreement. Detail is in the linked Decision log.

| ID | Question | Choice | Status | Proposed / approved | Date | Detail |
|---|---|---|---|---|---|---|
| D-01 | Identify stops by name or ID? | By name; screens offer a list | accepted | Claude Code / Nov 13 meeting (who approved not recorded) | Nov 13 | r3, 16:51–16:58 |
| D-02 | Result statuses and reason codes; first failure only; missing times; Sundays; which bus is chosen | First version as built | **open** (approval points 2a, 2c–2f) | Claude Code / — | Nov 13 | r3, 16:59 |
| D-03 | How to run one outing before screens | Command `check_outing.py` on files in `outings/`; plain lines in English; "No direct bus" wording | accepted | Claude Code / Taka | Nov 18 | r3, 16:24 |
| D-04 | Who the hand-checked outings are for, and why those times | An older resident who stopped driving, shopping; 09:00–13:00 and 15:30–20:00 | accepted | Claude Code / Taka | Nov 18 | r3, 16:55, 16:57 |
| D-05 | Midpoint content | Plan A plus a minimal web page | superseded by D-15 | Claude Code / Taka | Nov 18 | plan, 17:14 |
| D-06 | Planner sees residents' search records? | Not now; option for later | open (option); for ODPT, reopened as D-31 | Taka / — | Nov 18 | plan, 17:14 |
| D-07 | Walking: given or calculated? | Given minutes now; calculated (HokoNavi) for ODPT | accepted | Claude Code / Taka | Nov 18 | r3, 17:48 |
| D-08 | Walking input in the class version | One field 0/5/10/15; **no walking limit** | partly superseded by D-09 (one field → two); "no limit" **conflicts with the Dec 3 target** | Claude Code / Taka | Nov 18 | r3, 17:51 |
| D-09 | One walking value for both ends? | Two values, home side and destination side, each used both ways | accepted | Claude Code / Taka | Nov 18 | r3, 21:10 |
| D-10 | Show only the first failing reason in the video? | Yes, in Risks; whether the engine should report all reasons stays open | accepted for now | Claude Code / Taka | Nov 18 | r3, 22:06 |
| D-13 | Romanized stop names | A switch for the class demo; off by default and in ODPT | accepted | Taka / Taka | Nov 18 | plan, 17:26 |
| D-14 | Planner sees fictional resident checks (R9) | Yes, for Dec 3, fictional only, grouped | accepted | Alex / Alex, in the Nov 18 meeting with Taka | Nov 18 | build-brief, 17:36 |
| D-15 | Build the proposal's midpoint workspaces before the video | Yes: login, roles, map, stored baseline | accepted | Alex / Alex (Taka not recorded) | Nov 19 | plan, 03:57 |
| D-16 | Full proposal scope by Dec 3? | Yes; 20–30 cases as the working target | accepted by Alex; **Taka not recorded** | Alex / Alex | Nov 19 | plan and build-brief, Nov 19 |
| D-17 | Login in the class version? ODPT? | Class: yes (fictional, server-checked). ODPT: no login | accepted | Alex / Taka and Alex | Nov 19 | build-brief, 13:33 |
| D-18 | Put the midpoint video and slide in the repository? | Committed to main | accepted by Alex; **open** (meeting topic) | Alex / Alex | Nov 19 | plan, 08:01 |
| D-19 | "Phantom" fictional submissions for the planner demo | Proposal only | open | Alex / — | Nov 19 | plan, 03:40 |
| D-20 | Scope vs hours | Merged into the work-plan topic: hours, division, how we decide | open | Taka / — | Nov 18, Nov 19 | plan, 16:50 and 14:16 |
| D-21 | Reference outings | 5 cases; hc-003–005 checked by a person at the end, by either of us | accepted | Alex / Taka | Nov 19 | reference checks; plan 14:16 |
| D-22 | Making the repository public | Publish a clean copy, not this repository | accepted | Claude Code / Taka | Nov 17, Nov 19 | plan |
| D-23 | Which timetable data | An-bus GTFS from the GTFS Data Repository; not JR East on ODPT | accepted | Claude Code / Taka | Nov 13 | build-brief §3 |
| D-24 | Feed "Mar 2" vs PDF "Jun 1" | Different kinds of date, not a conflict; cite both | accepted (checked) | Claude Code / Taka | Nov 19 | reference checks, 14:16 |
| D-25 | ODPT finish date | Finish by Jan 7 (Taka away Dec 19–25 and Jan 8–10) | accepted | Taka / Taka (Alex not recorded) | Nov 19 | plan, 14:16 |
| D-26 | Several destinations in one outing? | Class: one. ODPT: several, as the input is already a list | class accepted (no reason recorded); ODPT **open** | Nov 13 skeleton / not recorded | Nov 13 | build-brief (old §1–2) |
| D-27 | Measure or estimate the residents affected? | Class: no; counts are checks, not people (no demand data, no real personal data). ODPT: estimate from a population model or not | class accepted (no reason recorded at the time); ODPT **open** | Nov 13 skeleton / not recorded | Nov 13 | build-brief (old §2) |
| D-28 | Serve visitors (N16)? | Not decided | **open** | Claude Code / — | Nov 19 | this draft |
| D-29 | Search for the best timetable automatically? | No; the planner compares given changes | accepted for the class version (no reason recorded); for ODPT, reopened as D-32 | Nov 13 skeleton / not recorded | Nov 13 | build-brief (old §2) |
| D-30 | Make bookings, or say a booking is available? | No; on-demand eligibility is not a booking | accepted | Nov 13 skeleton / project rule | Nov 13 | build-brief (old §2), CLAUDE.md |
| D-31 | Planner sees residents' reports in ODPT? | Yes, but only fictional reports bundled with the app; the public report action is a demo that sends and stores nothing (R11c) | **open** | Taka / — | Nov 20 | prompt log 16:34–16:38 |
| D-32 | Search for the timetable changes that fix the most failing outings in ODPT? | Yes, over fictional reports; shifts of existing trips first (R17) | **open** | Taka / — | Nov 20 | prompt log 16:18, 16:38 |
| D-33 | ODPT build order | Stage 1: public version, Japanese screens, report demo, grouped planner view → Stage 2: change search → Stage 3: on-demand (R12) if data exist on Dec 4 | **open** | Claude Code / — | Nov 20 | prompt log 16:38 |
| D-34 | Ask for age and purpose? | Optional coarse age band; purpose from a fixed list; ODPT only; nothing stored | **open** | Taka (age band: Claude Code) / — | Nov 20 | prompt log 16:34 |

*(D-11 and D-12 are left unused in this draft for numbering adjustments.)*

---
---

# Build Brief — 変更案（11/20 の会議用）

> **変更案、2026-11-19。Taka の依頼で Claude Code が作成。合意していない。** 今の [build-brief.md](build-brief.md) とは別の
> ファイルで、Taka と Alex が合意するまで今の build-brief.md が有効。*（下書き）* と書いた値は変えるための案。合意したら、これが
> build-brief.md に置き換わり、このファイルは消す。
>
> **2026-11-20 改訂。** SDM のコア科目の要件の定義（EM.411 Recitation 13「Requirements」、2025/10/21）と照らして直した。1節に
> システムの文脈、ニーズごとの use case、今どこまで満たされているかを足した。2節に運用の目的、運用要件（OR）、運用シナリオ、
> 有効性の尺度（MOE）を足し、R を「shall」の形・1文1機能に書き直して、検証の方法を付けた。
>
> **11/20 のさらに後で追加（すべて未決）：** ODPT 向けのコミュニケーションの道具と変更の探索。N18、OR11〜OR12、S4、M8〜M9、R11c、
> R16〜R20、D-31〜D-34。ODPT について D-06 と D-29 を見直す。

---

## 提案：なぜ、何を変えるか

### 問題

1. **文書どうし、また決めたことと、食い違っている。**
   - build-brief の結果の例が、今はない `max_walk_min` のまま。
   - R2 と 12/3 の目標に「徒歩の上限」「確かめた徒歩の接続」とある。11/18 17:51 には「授業版では徒歩の上限を設けない」と
     決めた。両方は成り立たない。
2. **授業版がすること、ODPT 版がすることが見えない。** ODPT は断片的な注記にしか出てこない（オンデマンドは「やらないこと」、
   計算する徒歩は注記、「ログインなし」は plan.md だけ）。ODPT の規定（2027/3/12 まで無償公開、必須のデータ）はどこにも書いていない。
3. **要件がニーズとつながっていない。** R1〜R9 はプロポーサルの文書から取った。ステークホルダーもニーズも書かれていないので、
   どのニーズに要件がないか、どの要件にニーズがないか（アカウント・地図・出力は理由なしの「横断的」項目）がわからない。
4. **決定が散らばり、状態がない。** 6つのファイルに約45件、時系列で、状況報告や作業メモと混ざっている。置き換わった決定は文章で
   つながるだけ。誰が何を決めてよいかが書かれておらず、ひとりの「決定」が確かめられないまま文書に入った。
5. **同じことが何か所にも書かれている。** 今の状態が README・build-brief・plan・unit doc に、範囲が build-brief と plan の両方にある。
6. **単位に中間の名前がついている**（`midpoint-workspaces`、`midpoint-reference-checks`）。12/3 を過ぎると古くなる。古い単位は要件の
   名前なので、切り方が混ざっている。
7. **R が要件の書き方になっていない。** 授業の定義では、要件は曖昧でなく、検証でき、必要なもので、「The system shall …」と書く。
   R1〜R9 は主語のない命令形で、R2・R3・R5・R9 はそれぞれ複数の機能を含む。R8 は解決策（「AI」）を書いている。「2〜3通り」
   「限られた追加の質問」は曖昧。R5 と R8 の「20問で評価」は検証のやり方で、システムがすることではない。ニーズと R の間の層である
   運用（ステークホルダー）要件がなく、運用シナリオと有効性の尺度もない。

### 変更

**A. 新しいファイルは作らない。1つの問いに置き場は1つ。**

| 問い | 唯一の置き場 |
|---|---|
| 今何が動くか。どう動かすか | README.md |
| 何を、誰のために、なぜ作るか。授業か ODPT か | build-brief.md（この下書き） |
| いつ、誰が、何時間 | plan.md |
| 各部分をどう作るか | docs/units/（設計の詳細と詳しい経緯） |
| AI に何を頼んだか | docs/prompt-log.md（そのまま） |

**B. build-brief.md は上から順に読む：** 文脈、ステークホルダーとニーズ（1節）→ 要件（2節：運用の目的 → 運用要件 →
シナリオと MOE → システム要件、授業と ODPT）→
結果の形とデータ（3節）→ テストと状態つきの単位（4節）→ 決定の台帳（5節）。「やらないこと」の一覧は別に作らない。外したものは、
取り消し線の選択肢・制約・重み0・台帳の行のどれかで表し、理由は台帳に書く。1〜2節を合わせて House of Quality（ニーズ × 要件）。2節には形態マトリクス（機能の要件 × 実現の
やり方。授業の案と ODPT の案に印）と、選択肢を絞る品質・制約も置く。4節がニーズから証拠までのトレーサビリティ。

**C. 決まり。** Claude Code と Codex の両方が従うよう CLAUDE.md に書く *（文案は下書き）*：

> - **1つの問いに置き場は1つ。** build-brief.md 0節の表に従う。今の状態は README.md 以外に書かない。
> - **決定の台帳。** 設計と範囲の決定は、1件ごとに build-brief.md 5節に1行：ID、問い、選んだもの、状態（未決／採用／D-xx で置き換え）、
>   提案者、承認者、日付。詳しい経緯は unit doc の Decision log に置いてよく、そこに ID を書く。台帳に行のない決定は決定扱いにしない。
>   1つの文書の中の言い回しや手順の選択（動画の台本など）には行は要らない。
> - **誰が決めるか。** 単位の中はその担当が決める。build-brief.md を変えるものは Taka と Alex の両方が要る。行に提案者と承認者を書く。
>   AI ツールが自分で決定を「採用」にすることはない。
> - **作業の終わりの確認。** 終える前に AI ツールが報告する：(1) README の外に書かれた状態、(2) この作業で決まったのに台帳に行のない決定。

**D. ほかに必要な変更**

- **CLAUDE.md：** 上の決まりを足す。プロンプトのログの決まりは残し、「unit doc の Decision log に書く」を「台帳に行を足し、詳細は
  unit doc に書く」にする。
- **plan.md：** 日程・担当・時間・「まだ確認が要ること」だけを残す。12/3 の目標の一覧はここの2節と4節へ、「見せるもの」と状態の
  メモは README へ移す。
- **README.md：** 今の状態の唯一の置き場になる。
- **docs/units/：** 12/3 のあと、`midpoint-workspaces` と `midpoint-reference-checks` を機能の名前に変える（例：`workspaces`、
  `reference-set`）。
- **古い経緯の項目はそのまま残す**（書き換えない）。台帳はそこを指すだけ。

**E. 11/20 に決めること**

1. この構成と、C の決まり。
2. 1節：ステークホルダー、ニーズ、重み。
3. 2節：機能／品質／制約の種類、R3 を分けること、R13 の取り下げ、候補 R10〜R15 を採るか、授業／ODPT の欄。
4. D-08 と 12/3 の目標の食い違い：授業版に徒歩の上限を入れるか。
5. D-26〜D-28：ODPT で目的地を複数にするか。ODPT で影響を受ける住民を推定するか。来訪者に応えるか。
6. 2節：運用の目的、OR1〜OR10 とその優先、3つのシナリオ、MOE、R の中の未決の数（[N]、[M]、[k]、[P]）。
7. ODPT 向けのコミュニケーションの道具と変更の探索（11/20 に追加）：N18、OR11〜OR12、S4、M8〜M9、R11c、R16〜R20、D-31〜D-34、
   未決の数 [k] と [s]。

---

## 0節 置き場所

提案 A の表のとおり。最終の文書でも、決まりの参照先としてこの節を残す。

## 1節 文脈、ステークホルダーとニーズ

**システムの文脈。** 対象のシステムは、群馬県安中市で、予定した日帰りの外出が市の路線バス（あんバス。GTFS に入っているのは4路線、
3節）の公表された時刻表の上で成り立つかを確かめるもの。境界の内側：時刻表のデータ、判定、結果とその説明、担当者による時刻表の変更の
比較。外側：バスの運行、予約、鉄道、タクシー。ODPT 版は、データがあればオンデマンドを加える。安中市の人口、動向、典型的な1日は
**まだ書いていない**（未決。公開の統計だけで書く）。

根拠は公開資料だけで、住民や担当者には聞き取りをしていない。「仮定」は根拠がまだないもの。use case は説明のための架空の例。
「今の充足」は、今ある手段（市の時刻表、経路検索のサービス）についての私たちの評価で、「未評価」は確かめていないもの。重みは 0〜5
*（下書き）*。授業版は先生が、ODPT 版は審査員が評価するので、重みが違う。**必須**と書いたニーズは満たすか満たさないかで、点に関係なく、
ほかのニーズと引き換えにしない。

| ID | ステークホルダー | use case（架空） | ニーズ（解決策に依らない） | 今の充足 | 根拠 | 授業の重み | ODPT の重み |
|---|---|---|---|---|---|---|---|
| N1 | 運転をやめた住民 | 朝、駅の近くで買い物をして、昼までに帰りたい | 行って、用事を済ませ、その日のうちに帰れるか知りたい | 一部：市は路線ごとに時刻表を出しているが、行きと帰りは手で組み合わせる。経路検索のサービスにあんバスが入っているか：未評価 | 統計局：免許を持たない高齢者の5割近くが移動に不便、特に病院（[r4_case07](https://www.stat.go.jp/dstart/case/pdf/r4/r4_case07.pdf)。元調査の年は未確認）。大仙市の乗合タクシー利用者アンケートの自由記述：病院が混むと 11時の帰りの便に間に合わない、帰りのバスが 12時まで無い（[PDF](https://www.city.daisen.lg.jp/uploads/contents/archive_0000001524_00/03_H30_noriai.pdf)） | 5 | 5 |
| N2 | 住民 | 10時に1時間ほどの通院の予約がある | 決まった予約の時刻を守る（通院など） | 低い：帰りの便と予約の終わる時刻を結びつけるものがない（私たちの評価） | 上の大仙市の自由記述（帰りが通院の終わる時刻に左右される） | 4 | 4 |
| N3 | 住民 | 行くか決める前に運賃を知りたい | 外出にいくらかかるか知りたい | 一部：あんバスの運賃は公表されている。外出全体の額は手で足す | 内閣府 R3：車の代わりにタクシーだと過疎地で年約50万〜229万円（モデル試算）（[PDF](https://www8.cao.go.jp/koutu/chou-ken/r03/kourei/pdf/file1.pdf)）。逆に、大仙市で「料金を安く」は 4.1%。費用は主張ではなく軸として扱う | 3 | 3 |
| N4 | 住民 | 10分ほどなら歩けるので、その範囲の案だけ欲しい | 歩ける範囲だけ歩きたい | 未評価 | 国交省 取組方針2026 が交通空白の例に「バス停から300m圏内だが坂道が多い団地」を挙げる（[PDF](https://www.mlit.go.jp/sogoseisaku/transport/content/002005747.pdf)） | 3 | 4 |
| N5 | 住民・家族・支援者 | 離れて住む家族が、親の通院を代わりに確かめる | アプリに慣れていなくても、または誰かの助けで使える | 未評価 | 仮定 | 2 | 5 |
| N6 | 住民 | 合うバスがないので、別の時間かオンデマンドならいけるか知りたい | バスがだめなとき、ほかに何ならいけるか知りたい（別の時間、オンデマンド） | 未評価（安中市のオンデマンドがデータを出しているか：12/4 に確認） | 小浜市 R4：デマンド利用者の 60% が運行日時の改善を希望（[PDF](https://www1.city.obama.fukui.jp/kurashi/kokyokotsu/osirasenado/p006143_d/fil/siryou1.pdf)）。ほかは仮定 | 2 | 4 |
| N7 | 町の交通担当者 | 町でひとりの交通担当者が、ある地区の住民がなぜ診療所に行けないかを知りたい | GIS の技能がなくても、外出を止めている条件を知りたい | 低い：一部の指標は GIS ソフトが要る（根拠） | 国交省の計画の手引きは「専任の担当者が１名又は不在」の団体向け（[ページ](https://www.mlit.go.jp/sogoseisaku/transport/sosei_transport_tk_000058.html)）。九州運輸局の評価の手引き：一部の指標は「GIS ソフトウェアを用いなければ算出できない」（[PDF](https://wwwtb.mlit.go.jp/kyushu/content/R4_hyouka.pdf)） | 5 | 4 |
| N8 | 担当者・協議会 | 協議会の前に、減便案でどの外出ができなくなるか見たい | 時刻表の変更で誰が助かり、誰が困るかを見たい | 低い：江津市では、住民が声を上げてから困りごとがわかった（根拠） | 総務省 R4 実態調査：江津市は減便案で帰りが 13時発になり、住民要望で 14時発に修正（[PDF](https://www.soumu.go.jp/main_content/000789182.pdf)） | 5 | 4 |
| N9 | 全員 | 結果を読む人が、どの時刻表から出たかを知りたい | 結果が公表された時刻表どおりだと信じられる | 未評価 | プロジェクトの決まり（「計算はコード、説明は AI」） | 5 | 5 |
| N10 | 住民 | 外出を保存するが、職員や近所の人に見られたくない | 自分の外出を他人に見られたくない | 対象外（今は外出を保存する手段がない） | プロジェクトの決まり（本物の個人データを置かない） | 4 | 3 |
| N11 | 先生（1.125） | README から動かし、なぜこう作ったかを読む | 動いて仕上がっている。設計の判断が説明されている。README から再現できる | 対象外 | 先生の最終の要件（plan.md） | 5 | 0 |
| N12 | ODPT 審査員 | 応募作を採点する | 基準①：社会課題の解決への寄与 | 対象外 | [challenge2026.odpt.org](https://challenge2026.odpt.org/) | 1 | 5 |
| N13 | ODPT 審査員 | 応募作を採点する | 基準②：オープンデータ活用のインパクト | 対象外 | 同上 | 1 | 5 |
| N14 | ODPT 審査員 | 応募作を採点する | 基準③：技術的な完成度 | 対象外 | 同上 | 1 | 4 |
| N15 | ODPT 審査員 | 応募作を採点する | 基準④：UI/UX の完成度 | 対象外 | 同上 | 1 | 5 |
| N16 | 来訪者（海外からを含む） | 駅から安中市の名所に行きたい | 車なしで目的地に行ける | 未評価 | 観光庁 R7 受入環境アンケート：交通機関の利用が困りごとの上位（[PDF](https://www.mlit.go.jp/kankocho/content/001998584.pdf)） | 0 | 2 |
| N17 | ODPT の主催者（事務局） | 応募作を規定と照らす | 応募条件：対象のデータセット（公共交通オープンデータセンターか GTFS データリポジトリ）を使う。コンテスト期間中（2027/3/12 まで）無償で公開する。期間中に開発者サイトから提出する。API の規約を守る | 対象外 | [challenge2026.odpt.org](https://challenge2026.odpt.org/) の応募規定 | 0 | 5（**必須**） |
| N18 | 住民 | 帰りの便の時刻が変わり、通院ができなくなった。そのことを町に知ってほしい | 成り立たない外出を町に伝えたい | 低い：声はアンケートや協議会で集めている（安中市での頻度は確かめていない）。江津市では、住民が声を上げてから時刻が直った（根拠） | 総務省 R4 実態調査、江津市（N8 と同じ）（[PDF](https://www.soumu.go.jp/main_content/000789182.pdf)）。住民がそのためにアプリを使うか：根拠なし（仮定） | 1 | 4 |

N12〜N15 と N17 は利用者のニーズではなく、評価する側がどう判断するか。OR と MOE を通して満たし、N17 は制約（R1、R11a、R11b）になる。

## 2節 要件

4つの層があり、それぞれ上の層にトレースする：**運用の目的** → **運用要件（OR）**、ステークホルダーが何をできなければならないか →
**運用シナリオと MOE**、うまくいっているかをどう判断するか → **システム要件（R）**、システムが何をするか。どの要件も
「The system shall …（システムは〜しなければならない）」の形で書き（プロセスの要件は「The project shall …」）、1文に機能は1つ。
**shall** は必須、*should* は望ましい、*may* は任意。角かっこの値は、これから合意する未決の数。

### 2.1 運用の目的

運転しなくなった住民と、その人たちを支える担当者が、動く前に、日帰りの外出が公表された時刻表の上で成り立つか、成り立たないならなぜかを
知れるようにする。

### 2.2 運用要件

優先 *（下書き）*：**必須** ＝ 12/3 の授業版に要る。**望ましい** ＝ 時間があれば授業版で。**ODPT** ＝ ODPT 版で。理由は1節の重みから：
授業版は N1、N2、N7、N8、N9、N11（重み5か4）で評価される。N5 と N6 が 4〜5 なのは ODPT だけ。

| # | 運用要件 | ニーズ | 優先 | 理由 |
|---|---|---|---|---|
| OR1 | 住民が用事の時刻と帰りの期限つきで外出を示したとき、システムは出発の前に、その外出が公表された時刻表の上で日帰りできるかを住民に伝えなければならない。 | N1、N2 | 必須 | 中心のニーズ。両方の版で重みが最も高い |
| OR2 | 外出が成り立たないとき、システムはそれを妨げている条件を利用者に伝えなければならない。 | N1、N7 | 必須 | 担当者には「だめ」だけでなく理由が要る（N7、重み5） |
| OR3 | システムは外出の費用を、またはそれが不明であることを、住民に伝えなければならない。 | N3 | 望ましい | 重み3。費用は軸であって主張ではない |
| OR4 | システムは、外出の両端で住民が歩く時間を考えに入れなければならない。 | N4 | 必須 | これがないと、歩くのが遅い人には結果が誤る。すでに作ってある（D-09） |
| OR5 | システムは、支援者が住民の代わりに外出を確かめられるようにしなければならない。 | N5 | ODPT | 授業では重み2、ODPT では5（基準④ UI/UX） |
| OR6 | 路線バスで外出が成り立たないとき、システムは別の時間かオンデマンドなら成り立つかを利用者に伝えなければならない。 | N6 | ODPT | オンデマンドのデータ次第（12/4 に確認） |
| OR7 | 時刻表の変更を決める前に、システムはその変更でどの外出ができるようになり、どの外出ができなくなるかを担当者に示さなければならない。 | N8、N7 | 必須 | 担当者の use case。授業で重み5 |
| OR8 | システムはどの答えにも、その答えのもとになったデータと前提を示さなければならない。 | N9 | 必須 | 信頼。プロジェクトの決まり。両方で重み5 |
| OR9 | システムは、ある住民の外出をほかの誰にも見せてはならない。 | N10 | 必須 | プライバシー。制約であり、引き換えにしない |
| OR10 | システムは、公開した手順から第三者が再現できなければならない。 | N11、N14 | 必須 | 先生の要件。ODPT の基準③ |
| OR11 | 外出が成り立たないとき、システムは住民がそれを担当者に知らせられるようにしなければならない。 | N18、N7 | ODPT | 成り立たない外出が起きたときに担当者に届く。公開版ではデモだけ（R11c） |
| OR12 | システムは担当者に、示した運行の制約の範囲で、成り立たない外出を最も多く成り立たせる時刻表の変更を示さなければならない。 | N8、N12、N14 | ODPT | 「確かめる」から「どう直すか」へ進む。ODPT の基準①と③ |

OR11〜OR12 は 11/20 に ODPT 向けに足した。授業の課題の「運用要件は10個まで」は課題の上限で、決まりではない。

N12（社会への効果）と N13（オープンデータの効果）は、OR1・OR2・OR7 を合わせて満たし、MOE で判断する。N16（来訪者）には OR がない：
D-28 が未決。

### 2.3 運用シナリオ

| # | シナリオ | 誰が、何がきっかけで | 手順とシステムのふるまい | 終わりの状態 | OR | テストのケース |
|---|---|---|---|---|---|---|
| S1 | 通院 | 運転をやめた住民が、10時の予約の前の晩に | 出発のバス停、診療所のバス停、日付、予約と所要時間、帰りの期限、両端の徒歩の分数を入れる → システムが行きと帰りの便を探す → 状態、時刻、運賃か「不明」、データと前提を示す | 住民がバスで行くかどうか、行けないならなぜかがわかる | OR1〜OR4、OR8 | hc-001、hc-002（買い物、D-04）。通院のケースを足す |
| S2 | 支援者が親のために確かめる | 離れて住む家族が、住民と電話しながら | 住民の代わりに外出を入れる → 同じ結果を平易な言葉で受け取る → 合うバスがなければ、別の時間かオンデマンドならいけるかを見る | 支援者が住民にどうすればよいか伝えられる | OR5、OR6、OR1、OR8 | ODPT。まだない |
| S3 | 担当者が減便案を確かめる | 町の交通担当者が、協議会の前に | 決めておいた時刻表の変更を選ぶ（例：江津市のように帰りの便が 14時から 13時になる）→ システムが保存した基準に対して参照の外出を判定し直す → 改善・悪化・不変・未解決を、妨げている条件つきで示す | 担当者が、その減便でどの外出ができなくなるかを協議会に示せる | OR7、OR2、OR8 | R6 のシナリオ。まだない |
| S4 | 知らせて直す（デモ） | 外出が成り立たない住民、次に担当者 | 住民が「町に知らせる」を押す → システムは送るはずの報告（外出、妨げている条件、データの版、任意の年代と目的）を見せ、デモで何も送らず保存もしないと示す → 担当者が同梱の架空の報告を、地域・時間帯・目的・年代ごとにまとめて開く → 最善の [k] 本の便のずらし方を求める → それで解決する報告、壊れる成り立っていた外出、運行の前提を見る → R6 の変更として当てる | 担当者が、公表された時刻表と示した前提の上で、最も多くの報告を解決する変更を示せる | OR11、OR12、OR7、OR8 | ODPT。まだない |

4つは、利用者（住民、支援者、担当者）、使い方（外出1件、外出のまとまり、変更の探索）、版（S1 と S3 は授業、S2 と S4 は ODPT）で違う。

### 2.4 有効性の尺度（MOE）

| # | MOE | 単位 | 目標 *（下書き）* | トレース | 測り方 | 授業 | ODPT |
|---|---|---|---|---|---|---|---|
| M1 | 手で確かめた外出と、状態と理由が一致する割合（未見のケースだけ） | ケースの % | 100 | OR1、OR2 | 未見のセットで `test_reference_outings` | する | する |
| M2 | 参照の外出のうち「判定できない」で終わる割合 | ケースの % | 報告する（目標は置かない） | OR1、OR8 | 参照のセットで数える | する | する |
| M3 | 出典・データの日付・前提を示す結果の割合 | 結果の % | 100 | OR8 | すべての結果をテストする | する | する |
| M4 | 時刻表の変更ごとに、改善・悪化・不変・未解決が手の確認と一致する割合 | ケースの % | 100 | OR7 | 変更ごとに参照のセットを手で確かめる | する | する |
| M5 | 運賃が不明と出る割合 | 便の % | 報告する（目標は置かない） | OR3 | 参照のセットで数える | R3c を作れば | する |
| M6 | 初めての利用者、または支援者が、外出1件の結果を得るまでの時間 | 分 | [未決] | OR1、OR5 | 代理のテスターで時間を測る | 測らない（限界として書く） | する |
| M7 | 第三者が README から結果を再現できる | 合否と、かかった分 | 合格 | OR10 | チームの外の人が README に従う | する | する |
| M8 | 選んだ変更で解決する架空の報告の割合と、壊れる成り立っていた外出の数 | 報告の %、件数 | 報告する。小さい [k] では全探索で見つけた最善と比べる | OR12 | 架空のセットで選び、全探索と比べる | しない | する |
| M9 | 報告の画面のうち、デモであり何も送らず保存しないと示すものの割合 | 画面の % | 100 | OR11（R11c） | テスト | しない | する |

**MOE で案を比べる。** M1〜M4 は、形態マトリクスのどの案でも同じ参照のセットで測る。たとえば R3a の選択肢 A（直通の便だけ）と
選択肢 B（片道1回まで乗り換え）を、成り立つ参照の外出の数と M2 で比べる。M6 は、ODPT の案（支援者のフォーム、日本語の画面）を
授業の案と分ける尺度。

**MOE がとらえないもの。** 住民が実際に外出を増やすか。変更で影響を受ける住民が何人か（D-27）。どちらも、持っていないデータが要る。
M8 は架空の報告で測るので、示せるのはやり方が動くことで、安中市に何が要るかではない。

### 2.5 システム要件

要件には**種類**がある。**機能**はシステムがすることで、形態マトリクスの行になる。**品質・制約**はどれだけよく、どんな条件の下でかを
言うもので、行にはならず、選択肢を絞る。**プロセス**の要件はシステムではなくプロジェクトにかかる。**R1〜R9 は今の要件を書き直したもの。
R10〜R15 は候補 *（下書き）*。** 1文に機能1つにするため、R3 を R3a〜R3c、R4 を R4a〜R4b、R5 を R5a〜R5b、R8 を R8a〜R8c、
R9 を R9a〜R9b、R11 を R11a〜R11b、R15 を R15a〜R15b に分けた。R13（計算する徒歩）は取り下げた。要件ではなく、R3b の選択肢の1つだから。
**検証の方法：** T ＝ テスト、D ＝ 実演、I ＝ 点検、A ＝ 分析。

| # | 種類 | 要件 | トレース | 検証 | 授業（12/3） | ODPT（1/11） |
|---|---|---|---|---|---|---|
| R1 | 機能 | システムは、選んだ路線の時刻表を、出典・取得日・有効期間と一緒に取り込まなければならない。 | OR8。N9、N13、N17 | T | あんバスの GTFS、4路線 | 同じ。R12 なら GTFS-Flex も |
| R2 | 機能 | システムは、外出1件を受け取らなければならない。外出は、出発のバス停、目的地のバス停、日付、用事の時間帯または予約の時刻と所要時間、帰りの期限、両端の徒歩の分数、乗り換えの上限、予算からなる。 | OR1、OR3、OR4。N1〜N5 | T | する。目的地は1件（D-26）。徒歩の上限は**未決（D-08 と 12/3 の目標）** | 目的地を複数にするか未決（D-26） |
| R3a | 機能 | 外出を判定するとき、システムは、用事の始まる前に着く行きの便と、用事の終わった後に出て帰りの期限までに着く帰りの便を、片道1回までの乗り換えで探さなければならない。 | OR1。N1、N2、N11、N12、N14 | T | する | する |
| R3b | 機能 | システムは、与えられた家側と目的地側の徒歩の分数を、行きと帰りの両方に足さなければならない。 | OR4。N4、N1 | T | する（与えた分数、D-09） | ほこナビが安中市を覆っていれば計算 |
| R3c | 機能 | システムは、各便の運賃を公表された運賃から出さなければならない。公表がなければ不明と出す。 | OR3。N3 | T | 望ましい | 未決 |
| R4a | 機能 | システムは、外出1件ごとに状態をちょうど1つ返さなければならない：時刻表上は成立／適した便なし／判定できない。 | OR1。N1、N9、N12 | T | する | `potentially_works_with_on_demand` を足す（R12） |
| R4b | 機能 | 状態が「時刻表上は成立」でないとき、システムは最初に満たされなかった条件を示さなければならない。 | OR2。N1、N7 | T | する（D-10） | 未決（すべての理由か） |
| R5a | プロセス | プロジェクトは、手で確かめた参照の外出 [N] 件でエンジンを検証しなければならない。そのうち [M] 件は、エンジンを固めるまで見ない。 | OR10。N9、N11、N14 | I | [N] は作業上の目標20〜30。11/20 には15件（未見5件）を提案 | 同じセットを、提出時の時刻表で照らし直す |
| R5b | 機能 | システムは、参照の外出の結果を、版のついた基準として保存しなければならない。 | OR7。N7、N8 | T | する | する |
| R6 | 機能 | 担当者が決めておいた時刻表の変更を当てたとき、システムは参照の外出それぞれを、基準と比べて改善・悪化・不変・未解決に分けなければならない。 | OR7。N8、N7、N12 | T | 2通り以上 | する |
| R7 | 品質 | システムは、どの結果にも、使った前提、データの出典、取得日、有効期間を示さなければならない。 | OR8。N9、N14 | T | する | する |
| R8a | 機能 | システムは、各結果を平易な言葉で説明し、使ったデータを示すか、不確かな点を述べなければならない。 | OR2、OR8。N1、N5、N9 | A（[P] 問） | する | 未決 |
| R8b | 品質 | 説明が出せないときも、システムは結果とその理由を示さなければならない。 | OR1。N9 | T | する | する |
| R8c | 機能 | システムは、結果についての追加の質問に、その結果と示したデータだけを使って答えなければならない。 | OR8。N5、N9 | A（[P] 問） | する | 未決 |
| R9a | 機能 | システムは担当者に、架空の住民の入力からの判定の件数を、地域・時間帯・用事の種類ごとにまとめ、住民の数ではなく判定の数と書いて示さなければならない。 | OR7。N7、N8 | D | する | する。同梱の架空の報告で、年代を足す（D-34） |
| R9b | 制約 | システムは担当者に、[k] 件より少ない判定のまとまりを示してはならない。 | OR9。N10 | T | する | 未決 |
| R10 | 品質 | *（候補）* システムは、支援者が住民の代わりに外出の判定を終えられるようにしなければならない。 | OR5。N5、N15 | D（代理のテスター） | 任意 | する |
| R11a | 制約 | *（候補）* システムは 2027/3/12 まで、誰でも無償で、ログインなしで使えなければならない。 | N17（必須） | I | しない | **必須** |
| R11b | 制約 | *（候補）* 公開するシステムは、利用者の外出を保存してはならない。 | OR9。N10、N17 | I | しない | **必須** |
| R11c | 制約 | *（候補）* 公開するシステムは、知らせる操作で入力されたものを送っても保存してもならず、その画面で、町には届かないデモであることを示さなければならない。 | OR11、OR9。N10、N17 | T | しない | R16 を作るなら**必須** |
| R12 | 機能 | *（候補）* 安中市のオンデマンド（GTFS-Flex）のデータがあるなら、システムは、オンデマンドなら外出が成り立つかを示さなければならない。予約できるとは言わない。 | OR6。N6、N13、N17、N12 | T | しない | データがあれば（12/4 に確認） |
| R13 | — | *取り下げ：計算する徒歩は R3b の選択肢 C* | — | — | — | — |
| R14 | 制約 | *（候補）* システムは、住民が保存した外出をその住民にだけ示さなければならない。 | OR9。N10、N11 | T | する | する（R11b で満たす） |
| R15a | 機能 | *（候補）* システムは担当者に、参照の外出とその状態を地図の上に示さなければならない。 | OR7。N7、N8、N15 | D | する | する |
| R15b | 機能 | *（候補）* システムは担当者が、結果をデータの版と一緒に出力できるようにしなければならない。 | OR8。N8、N13 | T | 望ましい | する |
| R16 | 機能 | *（候補）* 住民が成り立たない外出を知らせることを選んだとき、システムは、外出、妨げている条件、データの版、任意の年代と目的を含む報告を作らなければならない。 | OR11。N18、N7 | T | しない（次の段階） | する。デモとして（R11c） |
| R17 | 機能 | *（候補）* 成り立たない外出の集まりと、1本あたり [s] 分以内のずらしを [k] 本までという上限が与えられたとき、システムは、公表された時刻表の上で最も多くの外出を成り立たせるずらし方を選ばなければならない。 | OR12。N8、N12、N14 | T（小さい [k] では全探索と照らす） | しない | する（D-32） |
| R18 | 機能 | *（候補）* 選んだ変更の組ごとに、システムは、解決する外出、壊れる成り立っていた外出、使った運行の前提を示さなければならない。 | OR12、OR8。N8、N9 | T | しない | する |
| R19 | プロセス | *（候補）* プロジェクトは、架空の報告を、公開資料にもとづく記録した手順で作らなければならない。 | OR12。N9、N13 | I | しない | する |
| R20 | 制約 | *（候補）* システムは、架空の報告を示すすべての画面に、架空のデータによる実演であると表示しなければならない。 | OR8。N9 | T | する（R9a） | する |

**トレースの確認。** どの OR にも R が1つ以上ある（OR1：R2、R3a、R4a、R8b・OR2：R4b、R8a・OR3：R2、R3c・OR4：R2、R3b・
OR5：R10・OR6：R12・OR7：R5b、R6、R9a、R15a・OR8：R1、R7、R8a、R8c、R15b・OR9：R9b、R11b、R14・OR10：R5a と README の単位・OR11：R16、R11c・OR12：R17、R18、R19）。
どの R も OR にトレースする。例外は R11a で、N17 から直接来る（制約）。合意したら、これをコードのテストで確かめるとよい。

### 2.6 形態マトリクス、品質と制約、House of Quality

**形態マトリクス** *（下書き）*。行は機能の要件、列はそれを実現する別々のやり方。行ごとに1つずつ選ぶと1つの案（コンセプト）になる。
授業版と ODPT 版は、同じマトリクスから選んだ2つの案。取り消し線の選択肢は台帳の決定か制約で外れるもので、考えたことを示すために載せている。
なぜその選択肢にしたかは決定の台帳（5節）に書く。

| 機能 | 選択肢 A | 選択肢 B | 選択肢 C | 授業 | ODPT |
|---|---|---|---|---|---|
| R1 時刻表を得る | GTFS のファイルを取り込む | ODPT の API をその場で読む | 手で入れる | A | A |
| R2 外出の条件を受け取る | 自由に書く | バス停の一覧つきのフォーム | 支援者が本人と一緒に入れるフォーム | B | B ＋ C |
| R2 1回の外出の目的地の数 | 1件 | 複数（順番つき） | — | A（D-26） | 未決（D-26） |
| R3a 経路を探す | 直通の便だけ | 片道1回まで乗り換え | 汎用の経路探索（例：OpenTripPlanner） | B（今は A） | B |
| R3b 徒歩を扱う | なし | 与えた分数（家側と目的地側） | 場所から計算（ほこナビ） | B（D-09） | ほこナビが安中市を覆っていれば C、でなければ B |
| R3c 運賃を出す | ~~出さない~~ | 公表された均一運賃（あんバス 300円） | データの運賃表 | 未決 | 未決 |
| R4 結果を返す | 最初の理由だけ | すべての理由 | — | A（D-10） | 未決 |
| R6 時刻表の変更を比べる | 基準の写しに決めた変更を当てる | 担当者が入れた変更 | 成り立たない外出を最も多く直す変更を探す（R17。D-32 は未決） | A | A か B。D-32 を採れば C |
| R6 変更の効果を示す | 成り立つテスト用の外出と判定の件数の変化 | ＋ 行けるようになる住民の推定の変化（人口のモデルが要る） | — | A | 未決（D-27） |
| R8 結果を説明する | 理由コードからの定型文 | 定型文 ＋ 出典つきの AI | ~~自由な AI の回答~~（R7） | B | A か B（未決） |
| R9 住民の判定をまとめる | 粗い集団ごとの件数 | 地図の上で集団ごとの件数 | ~~1件ずつの記録~~（R14） | 未決 | 未決 |
| R12 オンデマンドを扱う | しない | オンデマンドなら成り立つかを示す | ~~予約する~~（D-30） | A | データがあれば B |
| R15 担当者に見せる | 表 | 地図と表 | 地図・表・根拠の出力 | C | C |
| R16 外出を知らせる | しない | 住民が写すか印刷して、町の既存の窓口に自分で出す報告 | アプリの「町に知らせる」。何も送らず保存しないデモ（R11c） | A | C（B は未決） |
| R17 変更を選ぶ | 貪欲法：最も多く直すずらしを足すことを繰り返す | [k] 本までのずらしの組をすべて調べる | 整数計画（ソルバーのライブラリが要る） | — | A。小さい [k] では B と照らす |
| R17 何を変えてよいか | 既存の便を [s] 分以内でずらす | ＋ 1便足す | ＋ 路線を変える | — | A（B は後で） |

**品質と制約、それぞれの版での満たし方：**

| 要件 | 何を外すか、何を求めるか | 授業 | ODPT |
|---|---|---|---|
| R5a 検証（プロセス） | どの選択肢も、手で確かめた外出と照らせること | [N] 件、未見 [M] 件 | 提出時に照らし直す |
| R7 結果に出典を示す | 出典を示せない回答（R8 の C）を外す | する | する |
| R10 やさしい・代理の利用 | 支援者のフォーム（R2 の C）と、平易で大きな文字を求める | 英語の画面とローマ字の切り替え（D-13） | 日本語の画面 |
| R11 無償で公開 | 手元だけのデモとアカウントを外す | —（手元のデモ） | 公開のウェブサイト。ログインなし（D-17）。何も保存しない |
| R14 外出は本人だけ | 1件ずつの記録を見せること（R9 の C）を外す | 架空のアカウント、サーバーで確かめる（D-17） | 何も保存しないので満たす（R11） |
| R11c 知らせるのはデモ | 公開版で報告を送ること・保存することを外す（R16 の C はデモになる） | — | デモの画面。何も送らず保存しない |
| R20 架空のデータの表示 | 架空の報告を示すすべての画面に表示を求める | R9a の画面 | R9a、R16、R17 の画面 |

**House of Quality** *（下書き）*。◎＝9、○＝3、△＝1。点＝重み × 強さの合計。手計算ではなくコードで出した。
列は 2.5 で分ける前に計算した：R4 は R4a〜R4b、R5 は R5a〜R5b、R8 は R8a〜R8c、R9 は R9a〜R9b、R11 は R11a〜R11b、R15 は
R15a〜R15b を表す。2.5 に合意したら、分けた要件ごとに計算し直す。
N18、R11c、R16〜R20（11/20 に追加）はまだ採点していない。

| ニーズ | 授業の重み | ODPT の重み | R1 | R2 | R3a | R3b | R3c | R4 | R5 | R6 | R7 | R8 | R9 | R10 | R11 | R12 | R14 | R15 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| N1 | 5 | 5 |  | ○ | ◎ | ○ |  | ◎ |  |  |  | ○ |  | ○ |  | ○ |  |  |
| N2 | 4 | 4 |  | ◎ | ◎ |  |  |  |  |  |  |  |  |  |  |  |  |  |
| N3 | 3 | 3 |  | ○ |  |  | ◎ |  |  |  |  |  |  |  |  |  |  |  |
| N4 | 3 | 4 |  | ○ |  | ◎ |  |  |  |  |  |  |  |  |  |  |  |  |
| N5 | 2 | 5 |  | ○ |  |  |  | ○ |  |  |  | ○ |  | ◎ |  |  |  |  |
| N6 | 2 | 4 |  |  |  |  |  |  |  |  |  |  |  |  |  | ◎ |  |  |
| N7 | 5 | 4 |  |  |  |  |  | ◎ | ○ | ○ |  |  | ○ |  |  |  |  | ◎ |
| N8 | 5 | 4 |  |  |  |  |  |  |  | ◎ |  |  | ○ |  |  |  |  | ○ |
| N9 | 5 | 5 | ◎ |  |  |  |  | ○ | ◎ |  | ◎ | △ |  |  |  |  |  |  |
| N10 | 4 | 3 |  |  |  |  |  |  |  |  |  |  | ○ |  | ○ |  | ◎ |  |
| N11 | 5 | 0 | ○ |  | ◎ | ○ | ○ |  | ◎ | ○ | ○ | ○ |  |  |  |  | ○ |  |
| N12 | 1 | 5 |  |  | ◎ |  |  | ○ |  | ◎ |  |  |  |  | ○ | ○ |  |  |
| N13 | 1 | 5 | ◎ |  |  | ○ |  |  |  |  |  |  |  |  | ○ | ◎ |  | ○ |
| N14 | 1 | 4 | ○ |  | ◎ |  |  |  | ◎ |  | ○ |  |  |  |  |  |  |  |
| N15 | 1 | 5 |  |  |  |  |  |  |  |  |  | ○ |  | ◎ | ○ |  |  | ○ |
| N16 | 0 | 2 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| N17 | 0 | 5 | ◎ |  |  |  |  |  |  |  |  |  |  |  | ◎ | ○ |  |  |
| **授業の点** | | | 72 | 75 | 144 | 60 | 42 | 114 | 114 | 84 | 63 | 44 | 42 | 42 | 21 | 45 | 51 | 66 |
| **ODPT の点** | | | 147 | 87 | 162 | 66 | 27 | 126 | 93 | 93 | 57 | 50 | 33 | 105 | 99 | 126 | 27 | 78 |

**下書きの行列から読めること**（11/20 に確かめる仮説で、結論ではない）：

- **授業の優先：** R3a（経路）、次に R4 と R5、その次に R6。**ODPT の優先：** R3a、次に R1（対象データの条件を担う）、R4 と R12
  （オンデマンド）、その次に R10（やさしい利用）。
- **両方で低い：** R8（AI）と R9（判定のまとめ）。時間が足りないとき、最初に話し合う対象。
- **R11 と R1 は必須の N17 を満たす**ので、点に関係なく ODPT では必要。
- **R14（プライバシー）は、授業版では架空のデータで満たすので点が低い。**それでも制約であることは変わらない。
- **穴：** N16（来訪者）に要件がない。D-28 で決める。R3 を分けたことで、N3（費用）に強いつながり（R3c）ができた。

## 3節 結果の形とデータ

**結果の形** — エンジンと画面が共有する形。例（架空）：

```json
{
  "outing_id": "demo-001",
  "status": "no_suitable_journey",
  "reason_code": "return_after_last_departure",
  "reason": "The stop is reached at 11:35, but the last suitable return bus leaves at 11:20.",
  "outward": { "trip_id": "...", "leave_home": "09:05", "depart": "09:10", "arrive": "09:30" },
  "activity": { "start": "09:35", "end": "11:30" },
  "return": null,
  "assumptions": { "walk_home_min": 5, "walk_dest_min": 5, "max_transfers": 0 },
  "data_version": "sample"
}
```

`status` は `works_by_timetable`、`no_suitable_journey`、`unable_to_determine`。ODPT で `potentially_works_with_on_demand` を足す
（R12）。エンジンは最初の理由だけを出す（D-10）。

**データ**

| データ | 出典 | ライセンス | 注記 |
|---|---|---|---|
| 安中市の路線バス（あんバス）GTFS | GTFS データリポジトリ `annakacity/annakashi-rosenbus` | CC BY 4.0 | 4路線（KS、LL、RL、MS）。データは「2026/03/02改正」、有効 2026-05-15〜2027-03-31。市の PDF の時刻表は「2026年6月1日現在」（D-24）。日曜・祝日・12/30〜1/3 は運休。安中駅−市役所線と碓氷線は入っていない |
| *（ODPT、R12 なら）* あんなカーの GTFS-Flex | 要確認 | 要確認 | 安中市の分はあるか |
| *（ODPT、R3b の C なら）* ほこナビ | 要確認 | 要確認 | 安中市を覆っているか |
| *（ODPT、R16〜R19）* 架空の住民の報告 | 私たちが作る（R19） | 私たちのもの。架空 | すべての画面で表示する（R20）。本物の個人データはない |

使わないもの：ODPT の JR 東日本のデータ（チャレンジ限定のライセンス。信越本線が入っているかもわからない）。

## 4節 単位

単位は、それだけで作って確かめられるかたまり。R はシステムが何をしなければならないか、単位はそれをどう作るか。

| 単位 | R | テストと証拠 | 状態（11/19） | 担当 | 詳細 |
|---|---|---|---|---|---|
| リポジトリ、README、AI ツールへの指示 | — | ほかの人が README から動かせる | 作業中 | Alex | README |
| 時刻表の取り込み | R1、R7 | `test_gtfs_import`、`test_fetch_gtfs` | あんバスの分は完了 | Taka | units/r1-gtfs-import.md |
| 判定エンジン | R2、R3a〜R3c、R4 | `test_journey`、`test_check_outing`。hc-001・hc-002 は手で確認済み | 直通の便と与えた徒歩は完了。乗り換え・運賃・予約時刻は未着手 | Taka | units/r3-journey-check.md |
| 参照の外出セットと基準 | R5 | `test_reference_outings`、`test_baseline`。5件中2件が手で確認済み | 5件。目標は未見の一部を含む20〜30件 | ふたり | units/midpoint-reference-checks.md |
| 住民と担当者の画面、結果カード | R2、R4、R7、R10、R15 | `test_web`、`test_midpoint_web`、`test_map` | 中間版は完了。出力は未着手 | Alex | units/midpoint-workspaces.md |
| アカウントと権限 | R14 | `test_access`、`test_web_security` | 完了（架空、手元） | Alex | units/midpoint-workspaces.md |
| シナリオ比較 | R6 | — | 未着手 | 未定 | — |
| 出典つきの AI の説明と評価 | R8 | 20問の評価 | 未着手 | 未定 | — |
| 架空の住民の判定のまとめ | R9 | — | 未着手 | 未定 | — |
| ODPT の公開版 | R11（R10、R12、R3b の C） | — | 未着手 | 未定 | — |
| 知らせる機能と変更の探索（ODPT） | R11c、R16〜R20 | — | 未着手 | 未定 | — |

## 5節 決定の台帳

状態：**未決**、**採用**、**D-xx で置き換え**。「提案／承認」は誰か。*記録なし* は、もう一方の同意が記録にないこと。詳細はリンク先の経緯。

| ID | 問い | 選んだもの | 状態 | 提案／承認 | 日付 | 詳細 |
|---|---|---|---|---|---|---|
| D-01 | バス停は名前で指定するか、ID か | 名前。画面では一覧から選ばせる | 採用 | Claude Code／11/13 の会議（承認者は記録なし） | 11/13 | r3、16:51–16:58 |
| D-02 | 結果の状態と理由コード。最初の理由だけ。欠けた時刻。日曜。どの便を選ぶか | 作ったとおりの最初の版 | **未決**（承認点 2a、2c〜2f） | Claude Code／— | 11/13 | r3、16:59 |
| D-03 | 画面の前に外出1件をどう動かすか | `outings/` のファイルに `check_outing.py` を流す。読める数行は英語。「No direct bus」の言い回し | 採用 | Claude Code／Taka | 11/18 | r3、16:24 |
| D-04 | 手で確かめた外出は誰のものか、なぜその時刻か | 運転をやめた高齢者の買い物。9:00〜13:00 と 15:30〜20:00 | 採用 | Claude Code／Taka | 11/18 | r3、16:55、16:57 |
| D-05 | 中間で何を見せるか | 案 A ＋ 最小の Web ページ | D-15 で置き換え | Claude Code／Taka | 11/18 | plan、17:14 |
| D-06 | 担当者が住民の検索記録を見るか | 今はしない。後の選択肢 | 未決（選択肢）。ODPT は D-31 で見直し | Taka／— | 11/18 | plan、17:14 |
| D-07 | 徒歩は与えるか計算するか | 今は与えた分数。ODPT で計算（ほこナビ） | 採用 | Claude Code／Taka | 11/18 | r3、17:48 |
| D-08 | 授業版の徒歩の入力 | 1項目、0／5／10／15。**徒歩の上限なし** | D-09 で一部置き換え（1項目 → 2項目）。「上限なし」は **12/3 の目標と食い違う** | Claude Code／Taka | 11/18 | r3、17:51 |
| D-09 | 両端で同じ徒歩の値を使うか | 家側と目的地側の2つの値。それぞれ行きと帰りに使う | 採用 | Claude Code／Taka | 11/18 | r3、21:10 |
| D-10 | 動画で「最初の理由だけ」を言うか | Risks に残す。エンジンがすべての理由を出すかは未決 | ひとまず採用 | Claude Code／Taka | 11/18 | r3、22:06 |
| D-13 | バス停名のローマ字 | 授業のデモ用の切り替え。既定と ODPT ではなし | 採用 | Taka／Taka | 11/18 | plan、17:26 |
| D-14 | 担当者が架空の住民の判定を見る（R9） | する。12/3 向け、架空だけ、まとめて | 採用 | Alex／Alex（11/18 の会議、Taka も同席） | 11/18 | build-brief、17:36 |
| D-15 | 動画の前に、プロポーサルの中間の画面を作るか | 作る：ログイン、役割、地図、保存した基準 | 採用 | Alex／Alex（Taka は記録なし） | 11/19 | plan、03:57 |
| D-16 | 12/3 までにプロポーサルの全範囲か | する。作業上の目標は20〜30件 | Alex が採用。**Taka は記録なし** | Alex／Alex | 11/19 | plan と build-brief、11/19 |
| D-17 | 授業版にログインを入れるか。ODPT は | 授業：入れる（架空、サーバーで確かめる）。ODPT：ログインなし | 採用 | Alex／Taka と Alex | 11/19 | build-brief、13:33 |
| D-18 | 中間の動画とスライドをリポジトリに入れるか | main にコミット済み | Alex が採用。**未決**（議題） | Alex／Alex | 11/19 | plan、08:01 |
| D-19 | 担当者のデモ用の「phantom」な架空の入力 | 案のみ | 未決 | Alex／— | 11/19 | plan、03:40 |
| D-20 | 範囲と作業時間 | 作業計画の議題にまとめる：時間、分担、意思決定の方法 | 未決 | Taka／— | 11/18、11/19 | plan、16:50 と 14:16 |
| D-21 | 参照の外出 | 5件。hc-003〜005 は最後に人が確かめる（どちらでもよい） | 採用 | Alex／Taka | 11/19 | 照合記録、plan 14:16 |
| D-22 | リポジトリの公開 | このリポジトリではなく、きれいな写しを公開する | 採用 | Claude Code／Taka | 11/17、11/19 | plan |
| D-23 | どの時刻表データを使うか | GTFS データリポジトリのあんバスの GTFS。ODPT の JR 東日本は使わない | 採用 | Claude Code／Taka | 11/13 | build-brief 3節 |
| D-24 | データの「3/2」と PDF の「6/1」 | 種類の違う日付で、食い違いではない。両方を書く | 採用（確認済み） | Claude Code／Taka | 11/19 | 照合記録、14:16 |
| D-25 | ODPT を仕上げる日 | 1/7 までに仕上げる（Taka は 12/19〜25 と 1/8〜10 は不在） | 採用 | Taka／Taka（Alex は記録なし） | 11/19 | plan、14:16 |
| D-26 | 1回の外出で目的地を複数にするか | 授業：1件。ODPT：複数（入力はすでにリスト） | 授業は採用（理由の記録なし）。ODPT は**未決** | 11/13 の骨組み／記録なし | 11/13 | build-brief（旧1〜2節） |
| D-27 | 影響を受ける住民の数を測る・推定するか | 授業：しない。件数は判定の数で人数ではない（需要のデータがない、本物の個人データを置かない）。ODPT：人口のモデルで推定するか | 授業は採用（当時の理由の記録なし）。ODPT は**未決** | 11/13 の骨組み／記録なし | 11/13 | build-brief（旧2節） |
| D-28 | 来訪者（N16）に応えるか | 未定 | **未決** | Claude Code／— | 11/19 | この下書き |
| D-29 | 最適な時刻表を自動で探すか | しない。担当者は与えた変更を比べる | 授業版は採用（理由の記録なし）。ODPT は D-32 で見直し | 11/13 の骨組み／記録なし | 11/13 | build-brief（旧2節） |
| D-30 | 予約する、または予約できると言うか | しない。オンデマンドの対象であることは予約ではない | 採用 | 11/13 の骨組み／プロジェクトの決まり | 11/13 | build-brief（旧2節）、CLAUDE.md |
| D-31 | ODPT で担当者が住民の報告を見るか | 見る。ただし同梱の架空の報告だけ。公開版の知らせる操作は、何も送らず保存しないデモ（R11c） | **未決** | Taka／— | 11/20 | プロンプトのログ 16:34〜16:38 |
| D-32 | ODPT で、成り立たない外出を最も多く直す時刻表の変更を探すか | 探す。架空の報告の上で、まず既存の便のずらし（R17） | **未決** | Taka／— | 11/20 | プロンプトのログ 16:18、16:38 |
| D-33 | ODPT を作る順番 | 段階1：公開版、日本語の画面、知らせるデモ、担当者のまとまりの表示 → 段階2：変更の探索 → 段階3：12/4 にデータがあればオンデマンド（R12） | **未決** | Claude Code／— | 11/20 | プロンプトのログ 16:38 |
| D-34 | 年齢と目的を聞くか | 任意の粗い年代。目的は決まった一覧から。ODPT だけ。何も保存しない | **未決** | Taka（年代は Claude Code）／— | 11/20 | プロンプトのログ 16:34 |

*（この下書きでは、番号の調整のため D-11 と D-12 は使っていない）*
