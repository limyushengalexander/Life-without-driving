# Build Brief

What we build, for whom and why, for the class version (Dec 3) and the ODPT version (Jan 11). Schedule, owners, hours and current
status are in [plan.md](plan.md); the [README](../README.md) is for outside readers. English first, Japanese below. If
the two differ, fix both. Adopted on 2026-11-20 (D-35); values marked *(draft)* are still to agree.

## §0. Where things go

| Question | The only place |
|---|---|
| How do I run it? What is it, for outside readers? | README.md (no internal status or history) |
| What works now? (current status) | plan.md "Current status" (the only place for current status) |
| What do we build, for whom, and why? Class or ODPT? | build-brief.md (this file) |
| When, who, how many hours? | plan.md |
| How is each part built? | docs/units/ (design detail and detailed history) |
| What did we ask the AI? | docs/prompt-log.md |

## §1. Context, stakeholders and needs

**System context.** The system of interest checks whether a planned same-day outing in Annaka City, Gunma, works by
the published timetable of the city's fixed-route buses (An-bus; 4 routes are in the GTFS feed, §3). Inside the
boundary: the timetable data, the check, the result and its explanation, and the planner's comparison of timetable
changes. Outside: running buses, bookings, rail, and taxis. The ODPT version adds on-demand service if its data
exist. Annaka reorganised its route buses and shared taxis from March 2026 and started the AI on-demand service
Anna-car citywide at the same time, under a public transport plan for FY2026–2030 ([plan summary](https://www.city.annaka.lg.jp/uploaded/attachment/20228.pdf)). About 30% of
residents live outside the public transport catchment; 78% of trips are by car and 0.1% by bus (plan summary, citing
the 2015 Gunma person-trip survey). These are historical planning figures, not current measurements. The planner's
separate city context uses 2020 Census population and work/study commuting counts (§3, D-54); one census year does
not establish a population trend or a typical resident's day, and these totals are not bus demand.

Evidence comes from public documents only; we have not interviewed residents or officials. "Assumption" means
we have no evidence yet. The use cases are illustrative and fictional. "Met today" is our assessment of existing
means (the city's timetables, route-search services); "not assessed" means we have not checked. Weights are 0–5
*(draft)*: the class version is judged by the professor, the ODPT version by the challenge judges, so the weights
differ. A need marked **must** is pass or fail: it is never traded off against the others, whatever the score.

| ID | Stakeholder | Use case (fictional) | Need (solution-neutral) | Met today | Evidence | Class wt | ODPT wt |
|---|---|---|---|---|---|---|---|
| N1 | Resident who no longer drives | Wants to shop near the station in the morning and be home by lunch | Know whether I can go, do the errand and get home the same day | Partly: the city publishes a timetable per route; going and coming back must be combined by hand. Whether route-search services include An-bus: not assessed | Statistics Bureau: nearly half of older people without a licence find getting around inconvenient, especially to hospital ([r4_case07](https://www.stat.go.jp/dstart/case/pdf/r4/r4_case07.pdf); year of the original survey not confirmed). Daisen City shared-taxi survey, free answers: if the hospital is busy they miss the 11:00 return trip; no bus back until 12:00 ([PDF](https://www.city.daisen.lg.jp/uploads/contents/archive_0000001524_00/03_H30_noriai.pdf)) | 5 | 5 |
| N2 | Resident | Has a 10:00 clinic appointment of about an hour | Keep a fixed appointment (for example a clinic) | Low: nothing links the return trip to when the appointment ends (our assessment) | Daisen City free answers above (return depends on when the hospital visit ends) | 4 | 4 |
| N3 | Resident | Wants to know the fare before deciding to go | Know what the outing costs | Partly: the An-bus fare is published; the total for an outing is added up by hand | Cabinet Office R3: replacing a car with taxis costs about ¥0.5–2.29 million a year in depopulated areas (model estimate) ([PDF](https://www8.cao.go.jp/koutu/chou-ken/r03/kourei/pdf/file1.pdf)). Against: in Daisen City only 4.1% asked for lower fares. So cost is an axis, not the main claim. Annaka (checked Nov 24, D-43): ¥300 per boarding with no transfer discount, so a round trip with a change costs ¥1,200 in cash; a one-day pass is ¥500; the 65+ discount coupons ended in December 2025 and no bus pass is issued to older residents; the city's support is taxi vouchers (75+ in the Annaka area), not usable on An-bus ([fares and passes](https://www.city.annaka.lg.jp/page/2441.html), [fare revision](https://www.city.annaka.lg.jp/uploaded/attachment/17177.pdf), [taxi vouchers](https://www.city.annaka.lg.jp/page/1909.html)) | 3 | 3 |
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
| N18 | Town transport planner | After the March 2026 reorganisation, the officer wants to know which outings residents now cannot make, before the plan's next review; residents report them | Know, between plan reviews, which outings residents cannot make, and why | Low: one resident survey per plan (Nov 2023, 2,002 sampled, 918 replies, asks "places you want to go but cannot"); workshops in May 2024 with 85 people in total (none in Matsuida); public comment on the plan (Nov–Dec 2025) received no comments; the plan's indicators are aggregates (ridership, satisfaction, coverage), none counts outings that cannot be made | Annaka City public transport plan, adopted Feb 26, 2026, FY2026–2030, final evaluation in FY2030 ([plan summary](https://www.city.annaka.lg.jp/uploaded/attachment/20228.pdf)); [2023 survey](https://www.city.annaka.lg.jp/uploaded/attachment/18105.pdf); [2024 workshops](https://www.city.annaka.lg.jp/uploaded/attachment/14094.pdf); [public comment](https://www.city.annaka.lg.jp/uploaded/attachment/20227.pdf). Gotsu City (as N8). Whether residents would report through an app: no evidence (assumption) | 3 | 5 |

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
| OR11 | When an outing cannot be completed, the system shall let the resident tell the planner about it. | N18, N7 | ODPT | The planner learns which outings fail between plan reviews (N18); a demo only in the public version (R11c) |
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
| S4 | Report and fix (demo) | The town's transport planner, after a timetable reorganisation; reports come from residents whose outings fail | The resident presses "Tell the town" → the system shows the report it would send (outing, failing condition, data version, optional age band and purpose) and states that it is a demo: nothing is sent or saved → the planner opens the bundled fictional reports, grouped by area, time band, purpose and age band → asks for the best [k] trip shifts → sees which reports they resolve, which working outings they break, and the operating assumptions → applies them as an R6 change | The planner can show which changes would resolve the most reported outings, by the published timetable and the stated assumptions | OR11, OR12, OR7, OR8 | ODPT; none yet |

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
| R2 | Function | The system shall accept one outing consisting of a start stop, a destination stop, a date, an activity window or an appointment time with its duration, a return deadline, walking minutes at each end, a transfer limit, a budget and an optional purpose from a fixed list. | OR1, OR3, OR4; N1–N5 | T | Yes, one destination (D-26). No walking limit (D-08). Purpose is reporting metadata, not a routing constraint (D-58) | Several destinations: open (D-26) |
| R3a | Function | When an outing is checked, the system shall find an outward journey that arrives before the activity starts and a return journey that leaves after it ends and arrives before the return deadline, with at most one transfer in each direction. | OR1; N1, N2, N11, N12, N14 | T | Yes | Yes |
| R3b | Function | The system shall add the given walking minutes at the home side and at the destination side to both journeys. | OR4; N4, N1 | T | Yes (given minutes, D-09) | Calculated if HokoNavi covers Annaka |
| R3c | Function | The system shall report each journey's fare from the published fares, or report the fare as unknown where none is published. | OR3; N3 | T | Should | Open |
| R4a | Function | The system shall return exactly one status for each outing: works by the published timetable, no suitable journey, or unable to determine. | OR1; N1, N9, N12 | T | Yes | Adds `potentially_works_with_on_demand` (R12) |
| R4b | Function | When the status is not "works by the published timetable", the system shall state the first condition that fails. | OR2; N1, N7 | T | Yes (D-10) | Open (all reasons?) |
| R5a | Process | The project shall verify the engine against [N] hand-checked reference outings, [M] of which are held out until the engine is frozen. | OR10; N9, N11, N14 | I | [N] = 20–30 working target; 15 with 5 held out proposed for Nov 20 | Same set, rechecked against the timetable at submission |
| R5b | Function | The system shall store the results of the reference outings as a versioned baseline. | OR7; N7, N8 | T | Yes | Yes |
| R6 | Function | When the planner applies a predefined or bounded custom timetable change (D-54), the system shall classify each reference outing as improved, worsened, unchanged or unresolved compared with the baseline. | OR7; N8, N7, N12 | T | At least 2 prepared changes, plus bounded custom changes and candidate ranking (D-54) | Yes |
| R7 | Quality | The system shall show, with every result, the assumptions used, the data source, the retrieval date and the service-validity dates. | OR8; N9, N14 | T | Yes | Yes |
| R8a | Function | The system shall explain each result in plain language, citing the data it used or stating what is uncertain. | OR2, OR8; N1, N5, N9 | A ([P] prompts) | Yes | Open |
| R8b | Quality | When the explanation is unavailable, the system shall still show the result and its reason. | OR1; N9 | T | Yes | Yes |
| R8c | Function | The system shall answer follow-up questions about a result using only that result and its cited data. | OR8; N5, N9 | A ([P] prompts) | Yes | Open |
| R9a | Function | The system shall show the planner counts of explicitly shared resident checks, grouped by area, time band and purpose, separately from generated sample checks and labelled as checks rather than residents. | OR7; N7, N8 | D | Local opt-in reports and separate 120-check sample, k=5 (D-58) | Bundled fictional reports and optional age band remain an open public-version proposal (D-31, D-34) |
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
| R16 | Function | When a resident explicitly shares a checked outing, the system shall produce a coarse report with area, purpose, departure time band, outcome and data version; a fuller failure report and optional age band remain ODPT candidates. | OR11; N18, N7 | T | Coarse local aggregation only; all three outcomes; no age or raw outing disclosure (D-58) | Fuller no-store report preview remains open (R11c) |
| R17 | Function | *(candidate)* Given a set of failing outings and a limit of [k] trip shifts of at most [s] minutes each, the system shall select the shifts that make the largest number of those outings work by the published timetable. | OR12; N8, N12, N14 | T (against exhaustive search for small [k]) | No | Yes (D-32) |
| R18 | Function | *(candidate)* With each selected set of changes, the system shall show the outings it resolves, the working outings it breaks, and the operating assumptions used. | OR12, OR8; N8, N9 | T | No | Yes |
| R19 | Process | *(candidate)* The project shall generate the fictional reports by a documented procedure based on public sources. | OR12; N9, N13 | I | No | Yes |
| R20 | Constraint | *(candidate)* The system shall identify generated reports wherever their aggregates are displayed and preserve their origin in evidence. | OR8; N9 | T | Yes (R9a): a local “Sample data” label beside generated statistics; provenance retained (D-55) | Yes: demonstration on fictional data |

**Trace check.** Every OR has at least one R (OR1: R2, R3a, R4a, R8b · OR2: R4b, R8a · OR3: R2, R3c · OR4: R2, R3b ·
OR5: R10 · OR6: R12 · OR7: R5b, R6, R9a, R15a · OR8: R1, R7, R8a, R8c, R15b · OR9: R9b, R11b, R14 · OR10: R5a and the
README unit · OR11: R16, R11c · OR12: R17, R18, R19). Every R traces to an OR, except R11a, which comes straight from N17 (a constraint). A test in code
should check this once agreed.

**Carried over from the Nov 19 Dec 3 target (formerly in plan.md).**

- **Source difference:** `proposal.pptx` says 10–15 hand-checked outings; `proposal.pdf`, the flow deck and the Word
  documents say 20–30. These are outing cases, not the software test count ([N] in R5a).
- Timetable and appointment times are Japan local time. A failed fixed-route check does not cover the unassessed
  Anna-car service, so it does not show that no car-free outing is possible.
- The Nov 19 target also listed: 3–5 destinations (now D-26: one), checked walking connections (D-08: ODPT, R3b option C), a
  clearly labelled test data refresh (R1), 20 AI evaluation prompts with no invented travel-critical facts ([P] in
  R8a and R8c), three proxy testers completing the core tasks (M6), and another student running the demo from the
  same data snapshot (M7). Which of these stay in the Dec 3 cut line is D-16.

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
| R6 Compare timetable changes | Predefined changes on copies of the baseline | Changes the planner enters | Search for the changes that fix the most failing outings (R17; D-32 open) | A + bounded B; rank a small candidate set under D-54, not full C | A or B; C if D-32 is accepted |
| R6 Report the effect of a change | Change in the number of test outings and checks that work | + Estimated change in residents who could make the trip (needs a population model) | — | A | open (D-27) |
| R8 Explain the result | Fixed sentence from the reason code | Fixed sentence + grounded AI with citations | ~~Free AI answer~~ (R7) | B | A or B (open) |
| R9 Group resident checks | Counts by coarse group | Counts by group on the map | ~~Individual records~~ (R14) | open | open |
| R12 Cover on-demand | None | Say whether on-demand could work | ~~Book a ride~~ (D-30) | A | B if the data exists |
| R15 Show the planner | Table | Map and table | Map, table and evidence export | C | C |
| R16 Report an outing | None | Resident explicitly shares a report | "Tell the town" in the app, as a demo that sends and stores nothing (R11c) | B: coarse local aggregation only (D-58) | C (B, including copy/print to town channels, open) |
| R17 Choose changes | Greedy: add the shift that fixes the most, repeat | Exhaustive search over all sets of up to [k] shifts | Integer programming (needs a solver library) | — | A, checked against B for small [k] |
| R17 What may change | Shift existing trips by up to [s] minutes | + Add one trip | + Change a route | — | A (B later) |

**Qualities and constraints, and how each version meets them:**

| Requirement | What it rules out or forces | Class | ODPT |
|---|---|---|---|
| R5a Verification (process) | Every option must be testable against hand-checked outings | [N] cases, [M] held out | Recheck at submission |
| R7 Results show sources | Rules out answers that cannot cite their source (R8 option C) | Yes | Yes |
| R10 Easy or assisted use | Forces the helper form (R2-C) and plain, large text | English screens with a romaji switch (D-13), consistent name readings across workspaces (D-57) | Japanese screens |
| R11 Free and public | Rules out a local-only demo and accounts | — (local demo) | Public website; no login (D-17); nothing stored |
| R14 Private outings | Rules out showing individual records (R9 option C) | Fictional accounts, checked on the server (D-17) | Met by storing nothing (R11) |
| R11c Report is a demo | Rules out sending or storing reports in the public version (R16 option C becomes a demo) | — | Demo screen; nothing sent or saved |
| R20 Generated data identified | Forces source identification where generated reports are displayed | “Sample data” beside R9a statistics, with provenance (D-55) | Fictional-data demonstration label on R9a, R16 and R17 screens |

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

**What the draft matrix suggests** (hypotheses to test, not conclusions):

- **Class priorities:** R3a (journeys), then R4 and R5, then R6. **ODPT priorities:** R3a, then R1 (it carries the
  target-data condition), R4 and R12 (on-demand), then R10 (easy use).
- **Low in both:** R8 (AI) and R9 (grouped checks). If hours run short, these are the first to discuss.
- **R11 and R1 serve N17, a must:** they are required for ODPT whatever their score.
- **R14 (privacy) scores low because the class version meets it with fictional data;** it is still a constraint.
- **Gap:** N16 (visitors) has no requirement: decided in D-28. Splitting R3 gave N3 (cost) a strong
  link (R3c).

### 2.7 Planner interaction and bounded options (D-53, D-54)

**Clarity (D-53).** Analytics brings reference outings and grouped fictional checks into one workspace, with their
different datasets labelled separately. Plain-language summaries and task labels precede expandable technical
evidence. A group below k=5 is hidden, not evidence of zero demand; the screen explains empty results and suggests
a broader grouping. An AI fallback is identified as a fixed explanation, with the calculated result still visible.
Downloaded JSON is indented for inspection. Private saved resident outings remain separate from planner datasets.

**Interface wording (D-55).** Use ordinary product language: **Reference outings** for the fixed comparison set
and **sample checks** for generated records. Avoid repeated class, demo and fictional wording in navigation,
forms, result text and a sitewide footer. A small **Sample data** label stays beside generated statistics;
downloaded evidence, source details and documentation retain their actual origin. AI uses the same neutral terms
and answers honestly if asked whether records are generated. This is a presentation change only: data, calculation,
permissions and the limits of the local application are unchanged. The wording does not claim a production deployment.

**Second-round feedback (D-57).** Remove the circled shortcut row beneath the planner introduction and the two
scenario-purpose cards. Keep the main navigation, reference/group sections and actual prepared-scenario controls.
Use a consistent green style for action buttons, including downloads, sign-out and map zoom. Place Annaka's
official context last in the main content, below explanations, evidence exports and version/source details.
Keep Area patterns prose short, with its sample/checks-not-residents label, counts and suppression threshold;
put longer percentage and suppression explanations in expandable details. When the existing romaji mode is
enabled, use the same supported Japanese-plus-Roman-letter labels in both workspaces, including saved outings,
planner choices, comparisons, options, group names and AI/fixed explanations. These are readings, not invented
English translations. Preserve original names, identifiers and exported data; missing readings remain visibly
original. Readings for six configured app area labels are derived from named GTFS stops after exact kana checks;
they are not official translated district names. The layout and label changes do not alter calculations or permissions.

**Purpose and explicit reporting (D-58).** The resident form accepts Hospital visit, Shopping, Office / errands,
Leisure, Other or Prefer not to say; purpose is optional and does not change the journey calculation. The confirmed
result offers **Share with planner**, separate from private saving, with a preview of the coarse report. Sharing
requires resident permissions, CSRF and unchanged signed inputs; the server calculates the outcome. The local
report store holds area, purpose, earliest-departure time band, outcome and feed identity, plus internal ownership
and a duplicate-prevention digest. No exact stops, outing date, full journey or account identity is exposed to
the planner. The configured origin mapping supplies six known areas; other origins remain unassigned.

Area patterns defaults to the selected feed's resident-shared checks, with the generated 120-check source available
separately. Each source uses k=5; HTML, evidence downloads and AI inputs include only shown groups, totals for those
groups and the number of hidden groups. Repeating the same checked submission from the same account adds no count.
Private saves do not share anything; shared checks do not enter the reference baseline or scenario comparisons.
This is an authenticated local class flow, not transmission to a municipality, a count of people, or a change to
the separate open ODPT no-store public-report proposal (D-31/D-34/R11c). Details: [R9 unit](units/r9-grouped-checks.md).

**Timetable changes and Find options (D-54).** The planner may remove one published trip, shift it by at most
60 minutes in either direction within the same day, or copy it to a selected day group. Copies use only dates with
existing service within the feed's validity; they do not create service on holidays or other non-service dates.
Comparisons keep outing conditions and the saved baseline fixed and apply changes in memory.

Find options compares the two prepared scenarios plus shifts of one selected trip in 5-minute steps, up to a chosen
limit of 30 minutes in either direction: at most 14 candidates against at most 16 reference outings. Code ranks
the candidates by most improved outings, then fewest worsened, then scenario ID to break ties. Unresolved results
are reported separately, not counted as benefits. At the user's explicit request, optional AI explains the highest-ranked
comparison; AI does not choose candidates, change inputs or apply changes. This bounded ranking extends D-29's
original class exclusion only as described here. It does not meet the full optimal-change search in R17, settle
D-32, estimate real resident benefits, or establish driver, vehicle, cost or operational feasibility.

**Geographical and statistical context (D-54, refined by D-56).** One Leaflet map overlays published GTFS route
lines and neutral stop markers on attributed OpenStreetMap streets, with a shared geographical projection and
pan/zoom. Leaflet 1.9.4 JavaScript and CSS are served locally with their BSD 2-Clause licence; street tiles need
internet access. If tiles fail, local vectors remain; a coordinate-based SVG is the no-JavaScript fallback.
The map does not represent complete citywide transport coverage, a selected journey or outcome markers.
Tile requests concern the public map area, not private outing inputs. Attribution stays visible, and there is
no bulk tile download or offline prefetch.
Separate 2020 citywide census facts show population and work/study commuting context with year, geography and
source. They are not current flows, bus ridership, local-area demand weights or generated resident records. Details
and authorization history are in [the workspace unit](units/midpoint-workspaces.md); current status is in plan.md.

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
| Annaka City 2020 Census context | City [Fourth Gender Equality Plan, p.5](https://www.city.annaka.lg.jp/uploaded/attachment/10798.pdf#page=10), [Urban Planning Master Plan, p.11](https://www.city.annaka.lg.jp/uploaded/attachment/17073.pdf#page=11) | Numeric facts transcribed with attribution; city source documents retain their [copyright terms](https://www.city.annaka.lg.jp/site/userguide/6997.html), not assumed open-licensed | Population 54,907; age 65+ 19,753; work/study commuters out of the city 12,047 and into the city 8,831. People, all transport modes, 2020; not daily trips or current bus demand. `data/context/annaka.json` keeps source, year and scope separate from fictional outings. |
| Integrated street-map context | [OpenStreetMap](https://www.openstreetmap.org/) with [Leaflet 1.9.4](https://leafletjs.com/reference-1.9.4.html) | © OpenStreetMap contributors; [attribution and licence](https://www.openstreetmap.org/copyright). [Leaflet source](https://github.com/Leaflet/Leaflet/tree/v1.9.4), BSD 2-Clause | GTFS vectors over street tiles in one map (D-56). Local library assets; online tiles follow the [tile policy](https://operations.osmfoundation.org/policies/tiles/), with no offline prefetch. Vectors remain if tiles fail; SVG fallback without JavaScript. |
| *(ODPT, if R12)* Anna-car GTFS-Flex | to check | to check | Does it exist for Annaka? |
| *(ODPT, if R3b option C)* HokoNavi | to check | to check | Does it cover Annaka? |
| *(ODPT, R16–R19)* Fictional resident reports | Generated by us (R19) | Ours; fictional | Labelled on every screen (R20); no real personal data |

Not used: JR East data on ODPT (Challenge-only licence; may not cover the Shinetsu Line).

## §4. Units

A unit is a piece we build and check on its own. An R says what the system must do; a unit is how we build it.
The status of each unit is in plan.md "Current status".

| Unit | R | Tests and evidence | Owner | Detail |
|---|---|---|---|---|
| Repository, README, AI tool instructions | — | Another person runs it from the README | Alex | README |
| Timetable import | R1, R7 | `test_gtfs_import`, `test_fetch_gtfs` | Taka | units/r1-gtfs-import.md |
| Journey engine | R2, R3a–R3c, R4 | `test_journey`, `test_check_outing`; hc-001, hc-002 hand-checked | Taka | units/r3-journey-check.md |
| Reference outing set and baseline | R5 | `test_reference_outings`, `test_baseline` | Both | units/midpoint-reference-checks.md |
| Resident and planner workspaces, result card | R2, R4, R7, R10, R15 | `test_web`, `test_midpoint_web`, `test_map` | Alex | units/midpoint-workspaces.md |
| Accounts and permissions | R14 | `test_access`, `test_web_security` | Alex | units/midpoint-workspaces.md |
| Scenario comparison | R6 | — | To assign | — |
| Grounded AI explanation and evaluation | R8 | 20-prompt evaluation | To assign | — |
| Grouped fictional resident checks | R9 | — | To assign | — |
| ODPT public version | R11 (R10, R12, R3b option C) | — | To assign | — |
| Report and change search (ODPT) | R11c, R16–R20 | — | To assign | — |

**Build order to Dec 3 (D-37).** All three tiers are to be built by Dec 3, in this order. A tier is started only
when the one before works. Checkpoints are in plan.md.

| Tier | What it lets us show | Requirements |
|---|---|---|
| 1 | A resident checks an outing (with one transfer, an appointment time and the fare) and asks the AI about the result; the planner applies a timetable change and sees which outings it helps or harms; checked on held-out cases and reproducible from the README | R3a, R2 appointment time (D-41), R3c, R8a–R8c (resident), R5a ([N] = 15, [M] = 5, including hc-003–005), R5b, R6 (2 changes), M7, final video |
| 2 | + The AI explains a timetable comparison to the planner; results can be exported with their evidence | R8a on R6 results (planner P1), R15b, R8 evaluation with [P] = 10 |
| 3 | + The planner sees grouped fictional resident checks and can ask the AI about the results; more cases, a fuller AI evaluation, proxy users | R9a, R9b, R5a ([N] = 20–30), R8c on the baseline (planner P2), R8 evaluation with [P] = 20, M6 (3 proxy users) |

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
| D-08 | Walking input in the class version | One field 0/5/10/15; **no walking limit** | accepted, confirmed Nov 20: no walking limit in the class version; a limit comes with calculated walking in ODPT (R3b option C). One field → two by D-09 | Claude Code / Taka (Nov 18); confirmed by Taka and Alex, Nov 20 | Nov 18, Nov 20 | r3, 17:51; Decision log below, 2026-11-20 17:42 |
| D-09 | One walking value for both ends? | Two values, home side and destination side, each used both ways | accepted | Claude Code / Taka | Nov 18 | r3, 21:10 |
| D-10 | Show only the first failing reason in the video? | Yes, in Risks; whether the engine should report all reasons stays open | accepted for now | Claude Code / Taka | Nov 18 | r3, 22:06 |
| D-13 | Romanized stop names | A switch for the class demo; off by default and in ODPT | accepted | Taka / Taka | Nov 18 | plan, 17:26 |
| D-14 | Planner sees fictional resident checks (R9) | Yes, for Dec 3, fictional only, grouped | accepted | Alex / Alex, in the Nov 18 meeting with Taka | Nov 18 | build-brief, 17:36 |
| D-15 | Build the proposal's midpoint workspaces before the video | Yes: login, roles, map, stored baseline | accepted | Alex / Alex (Taka not recorded) | Nov 19 | plan, 03:57 |
| D-16 | Full proposal scope by Dec 3? | Yes; 20–30 cases as the working target | superseded by D-37 | Alex / Alex | Nov 19 | plan and build-brief, Nov 19 |
| D-17 | Login in the class version? ODPT? | Class: yes (fictional, server-checked). ODPT: no login | accepted | Alex / Taka and Alex | Nov 19 | build-brief, 13:33 |
| D-18 | Put the midpoint video and slide in the repository? | Keep the midpoint video and slide in git; do not commit the Dec 3 video for now | accepted (Nov 20) | Alex / Taka and Alex | Nov 19, Nov 20 | plan, 08:01; Decision log below, 2026-11-20 17:50 |
| D-19 | "Phantom" fictional submissions for the planner demo | Proposal only | open | Alex / — | Nov 19 | plan, 03:40 |
| D-20 | Scope vs hours | Merged into the work-plan topic: hours, division, how we decide | open | Taka / — | Nov 18, Nov 19 | plan, 16:50 and 14:16 |
| D-21 | Reference outings | 5 cases; hc-003–005 checked by a person at the Nov 27 meeting, by either of us; the 5 held-out cases are prepared by Alex separately (with Claude or Codex) | accepted | Alex / Taka (Nov 19); Taka and Alex (Nov 20) | Nov 19, Nov 20 | reference checks; plan 14:16; Decision log below, 2026-11-20 17:50 |
| D-22 | Making the repository public | Publish a clean copy, not this repository | accepted | Claude Code / Taka | Nov 17, Nov 19 | plan |
| D-23 | Which timetable data | An-bus GTFS from the GTFS Data Repository; not JR East on ODPT | accepted | Claude Code / Taka | Nov 13 | build-brief §3 |
| D-24 | Feed "Mar 2" vs PDF "Jun 1" | Different kinds of date, not a conflict; cite both | accepted (checked) | Claude Code / Taka | Nov 19 | reference checks, 14:16 |
| D-25 | ODPT finish date | Finish by Jan 7 (Taka away Dec 19–25 and Jan 8–10) | accepted | Taka / Taka (Alex not recorded) | Nov 19 | plan, 14:16 |
| D-26 | Several destinations in one outing? | Class: one. ODPT: several, as the input is already a list | class accepted (no reason recorded); ODPT **open** | Nov 13 skeleton / not recorded | Nov 13 | build-brief (old §1–2) |
| D-27 | Measure or estimate the residents affected? | Class: no; counts are checks, not people (no demand data, no real personal data). ODPT: estimate from a population model or not | class accepted (no reason recorded at the time); ODPT **open** | Nov 13 skeleton / not recorded | Nov 13 | build-brief (old §2) |
| D-28 | Serve visitors (N16)? | Not decided | **open** | Claude Code / — | Nov 19 | build brief, Nov 19 |
| D-29 | Search for the best timetable automatically? | No general best-timetable search; given changes plus the bounded candidate ranking described in D-54 | original class exclusion accepted (no reason recorded); extended only by D-54 (open); for ODPT, reopened as D-32 | Nov 13 skeleton / not recorded; D-54 records the new authorization | Nov 13; Dec 2 extension | build-brief (old §2); D-54 below |
| D-30 | Make bookings, or say a booking is available? | No; on-demand eligibility is not a booking | accepted | Nov 13 skeleton / project rule | Nov 13 | build-brief (old §2), CLAUDE.md |
| D-31 | Planner sees residents' reports in ODPT? | Yes, but only fictional reports bundled with the app; the public report action is a demo that sends and stores nothing (R11c) | **open** | Taka / — | Nov 20 | prompt log 16:34–16:38 |
| D-32 | Search for the timetable changes that fix the most failing outings in ODPT? | Yes, over fictional reports; shifts of existing trips first (R17) | **open** | Taka / — | Nov 20 | prompt log 16:18, 16:38 |
| D-33 | ODPT build order | Stage 1: public version, Japanese screens, report demo, grouped planner view → Stage 2: change search → Stage 3: on-demand (R12) if data exist on Dec 4 | **open** | Claude Code / — | Nov 20 | prompt log 16:38 |
| D-34 | Ask for age and purpose? | Optional coarse age band; purpose from a fixed list; ODPT only; nothing stored | **open** | Taka (age band: Claude Code) / — | Nov 20 | prompt log 16:34 |
| D-35 | Adopt the revised build brief, the one-place-per-question structure and the CLAUDE.md rules? | Yes; the proposal replaced this file, status moved to README, plan.md keeps schedule, owners and hours | accepted | Taka (drafted by Claude Code) / Taka and Alex | Nov 20 | Decision log below, 2026-11-20 |
| D-36 | Whose need is N18? | The town transport planner's: know, between plan reviews, which outings residents cannot make; residents are the ones who report | accepted | Taka / Taka and Alex | Nov 20 | Decision log below, 2026-11-20 17:18 |
| D-37 | What do we build by Dec 3, and in what order? | All of Tiers 1–3 (§4), as the build order; the resident AI is in Tier 1; planner AI: explain a comparison (Tier 2), questions on the baseline (Tier 3) | accepted | Alex / Taka and Alex | Nov 20 | Decision log below, 2026-11-20 17:35 |
| D-38 | Which outing is the first transfer case for R3a? | Tomaru Danchi → Annaka Station (transfer) → Usui Hospital, weekday, 9:00 appointment; times to be hand-checked. Minimum transfer time = walking between the two poles + a 2-minute margin (OpenTripPlanner's default), counted as arrival + minimum ≤ departure; the result shows the waiting time, the next option if the connection is missed, and that no delay data are published. Walking speed: D-39 | accepted (walking speed: D-39) | Claude Code / Taka and Alex | Nov 20 | r3, 2026-11-20 17:47, 17:55 and 18:04 |
| D-39 | Walking speed for the walk between poles in D-38? | 80 m per minute (1.33 m/s), from Article 9(9) of the enforcement rules of the real-estate advertising code (不動産の表示に関する公正競争規約施行規則); equals the OpenTripPlanner v2.4 default; 1.0 m/s (60 m per minute) as an option for older users (Seino et al., PLoS ONE 2014: mean 0.92–1.16 m/s at 80+). Distance between poles is straight-line from the feed, with no detour factor (none sourced), so walks may come out short | accepted | Claude Code / Taka and Alex | Nov 24 | r3, 2026-11-24 11:55 |
| D-40 | With transfers, which journey does R3a choose? | The one that reaches its end stop earliest; if several arrive at the same time, the one that leaves latest (shortest time on the way, including transfer waits); if still equal, the latest boarding of the last bus, so a loop bus passing the transfer stop twice is not ridden round the loop (added Nov 24 13:38, Taka). Same rule as the direct-bus engine. Other candidates are used only as the backup if a connection is missed (D-38) | accepted (unit owner, r3) | Claude Code / Taka | Nov 24 | r3, 2026-11-24 12:51 and 13:38 |
| D-41 | When are appointment times (R2) built? | Moved from Tier 2 to Tier 1, built with R3a on Nov 24, so the hand-checked Tomaru Danchi case (9:00 appointment) can be the R3a test. Changes the D-37 tier table | accepted | Claude Code / Taka and Alex | Nov 24 | Decision log below, 2026-11-24 12:55 |
| D-42 | R3a and appointment input and output | Destination field `appointment` ("HH:MM", optional); `max_transfers` 0 or 1; transfers at any stop with the same name; reason code `arrives_after_appointment`; outputs `legs`, `transfers`, `backup` and a no-delay-data note, keeping the existing fields | accepted (unit owner, r3) | Claude Code / Taka | Nov 24 | r3, 2026-11-24 13:26 |
| D-43 | How does R3c report fares and a budget? | Fare per boarding from the feed's `fare_attributes` and `fare_rules` (An-bus: ¥300, no transfer discount), stated as "adult, cash"; a route without a published fare makes the fare unknown, never ¥0; the disability half fare is a note only. Optional input `budget_yen`, compared with the cheapest published way to pay (cash, or a day pass covering every bus; added Nov 24 14:03, Taka); reason codes `over_budget` and `fare_unknown`. A small data file sourced from the city's page gives the ¥500 one-day pass, and the result shows it when cheaper. Findings added to N3 | accepted | Claude Code / Taka and Alex | Nov 24 | Decision log below, 2026-11-24 13:49; r3, 2026-11-24 14:03 |
| D-44 | R6: how are timetable changes written and outings labelled, and which two changes are frozen? | JSON scenario files (`remove_trip`, `shift_trip`, `add_copy`) applied in memory; labels improved / worsened / unchanged / unresolved against the result without the change (both working: home earlier is better, then leaving later). Frozen: s1 removes the 11:35 KS (harms hc-001 and tc-001); s2 runs the weekday-only 18:05 KS on Saturdays (helps hc-002) | accepted (Alex agreed Nov 26; existing Taka agreement) | Claude Code / Alex and Taka | Nov 24 | units/r6-scenario-comparison.md, 2026-11-24 14:09; Alex reply 2026-11-26 13:39:01.651 |
| D-45 | Which AI explains results (R8), at what cost, and how is it kept to the data? | MIT Parley API (Anthropic Messages format), Claude Opus 5.5 at low effort, within MIT's free monthly API credit; the `anthropic` package as an optional extra; each person's own key in the git-ignored `.env`. The AI gets only the outing and result; code checks every time, yen amount, number of minutes and stop name in the answer against them (or the person's own question) and otherwise shows the fixed sentence (R8b) | accepted (Alex agreed Nov 26; existing Taka agreement) | Claude Code / Alex and Taka | Nov 24 | units/r8-explanation.md, 2026-11-24 15:22; Alex reply 2026-11-26 13:39:01.651 |
| D-46 | How does the planner AI explain a scenario comparison (P1, Tier 2)? | The same explanation layer and checks as R8, with the comparison as the only data; code also checks every count of outings and every outing id; otherwise a summary written by code; `--explain` on `scripts/compare_scenario.py`; Japanese by default | accepted (Alex agreed Nov 26; existing Taka agreement) | Claude Code / Alex and Taka | Nov 25 | units/r8-explanation.md, 2026-11-25 11:02; Alex reply 2026-11-26 13:39:01.651 |
| D-47 | How is R8 evaluated with [P] prompts? | A person grades every answer (correct / invented / missing / wrong); the harness records the AI's own reply as well as what was shown, so discarded answers are counted; the AI never sees expected answers or notes (`input_only`); prompts in `evals/r8-prompts.json`, 20 drafted by Claude Code (p01–p10 for Tier 2) for Taka to review | accepted (Alex agreed Nov 26; Taka approved Nov 27, including the 20 prompts as drafted) | Claude Code / Alex and Taka | Nov 25, Nov 27 | units/r8-explanation.md, 2026-11-25 11:08 and 11:28, 2026-11-27 14:55; Alex reply 2026-11-26 13:39:01.651 |
| D-48 | Where do R9's fictional checks come from, how are they grouped, and what is [k]? | 120 checks generated by `scripts/make_fictional_checks.py` with a fixed seed and a written procedure (`fictional/checks.json`); grouped by area, time band or purpose, or combinations; k = 5; only the number of hidden groups is shown | accepted (Alex agreed Nov 26; existing Taka agreement) | Claude Code / Alex and Taka | Nov 25 | units/r9-grouped-checks.md, 2026-11-25 11:10; Alex reply 2026-11-26 13:39:01.651 |
| D-49 | What does the planner AI get when asked about the baseline (P2, Tier 3)? | The stored, versioned baseline (counts per status and each outing with its result), and the R9 groups on request; P1's checks with the baseline's ids and counts; a code-written summary as the fallback; `scripts/ask_planner.py` | accepted (Alex agreed Nov 26; existing Taka agreement) | Claude Code / Alex and Taka | Nov 25 | units/r8-explanation.md, 2026-11-25 11:12; Alex reply 2026-11-26 13:39:01.651 |
| D-50 | How do the agreed engines connect to the web workspaces and evidence export? | Implementation: scenario POST compares fixed inputs with the saved baseline; stale baseline rejected; JSON downloads include feed, baseline and scenario identity; AI is explicit POST with fallback, no raw provider errors; R9 uses fixed k=5 and separate generated records | accepted (Taka approved Nov 27; Alex approved Nov 27 at 17:47:43.963 Boston) | Codex / Taka and Alex | Nov 26, Nov 27 | units/midpoint-workspaces.md, 2026-11-27 17:47:43.963 |
| D-51 | Where does current status live, and who is the README for? | Current status moves from README.md to a "Current status" section of plan.md (with the developer notes); README.md is rewritten for outside readers such as the professors, with no names, owners, internal history or links to internal documents | accepted (Taka approved Nov 27; Taka states that Alex also approved) | Taka (drafted by Claude Code) / Taka and Alex | Nov 27 | below, 2026-11-27 22:26; plan.md "Current status" |
| D-52 | How can a resident check the next day with the same outing conditions? | A dated “Check next day — YYYY-MM-DD” button on the result explicitly confirms a fresh calculation for the selected outing date + 1; all other inputs stay fixed. No natural-language-triggered calculation, AI action tool or automatic save | open (Alex explicitly chose the button; Taka's confirmation not recorded) | Alex / Alex, Nov 29 at 13:46:21.338 Boston; Taka not recorded | Nov 29 | units/midpoint-workspaces.md, 2026-11-29 13:46:21.338 |
| D-53 | How should the tester feedback change the workspaces? | Plain-language summaries and task labels; technical evidence in expandable details; one Analytics workspace with distinct reference/grouped datasets; explain suppression and AI fallback; readable JSON exports | open (implemented under Alex's explicit request; Taka's confirmation not recorded) | Alex / Alex, Dec 2 at 04:06:16.673 Boston, all suggestions confirmed at 04:15:04.318; Taka not recorded | Dec 2 | [Workspace unit](units/midpoint-workspaces.md); history below |
| D-54 | How far does the request for new data and AI recommendations extend class scope? | Bounded custom single-trip changes and code-ranked candidates (§2.7); optional AI explains the highest-ranked comparison only; attributed OSM street context; separate dated city population/commuting facts. No full R17 optimum search or operational-feasibility claim | open (implemented under Alex's explicit scope authorization; Taka's confirmation not recorded; D-32 remains open) | Alex / Alex, Dec 2 at 04:15:04.318 Boston; Taka not recorded | Dec 2 | [Workspace unit](units/midpoint-workspaces.md); history below |
| D-55 | How should the interface present the product without repeated classroom labels? | Neutral “Reference outings” and “sample checks” wording; no global demo footer; small “Sample data” label beside generated statistics. Evidence/source provenance and truthful AI answers about origin remain. Presentation only; data, engine and permissions unchanged | open (Alex explicitly authorized the wording change; Taka's confirmation not recorded) | Alex / Alex, Dec 2 at 07:43:25.086 Boston; Taka not recorded | Dec 2 | [Workspace unit](units/midpoint-workspaces.md); history below |
| D-56 | Should the street map and route/stop diagram be combined? | Refine D-54 to one Leaflet 1.9.4 map with GTFS routes and neutral stops over OSM streets in a shared pan/zoom. Locally served assets/licence, visible attribution, online tiles, vector retention on tile failure and SVG fallback. No selected trips, outcomes or private data on the map | open (Alex explicitly clarified and authorized the combined display; Taka's confirmation not recorded) | Alex / Alex, Dec 2 at 08:12:36.265 Boston; Taka not recorded | Dec 2 | [Workspace unit](units/midpoint-workspaces.md); history below |
| D-57 | How should the second tester report refine the interface? | Remove the circled shortcut row and scenario-purpose cards, keep real controls; green action buttons; Annaka context last; shorter grouped prose with semantics retained. Consistent supported Roman-letter readings beside Japanese names; data, exports, engine and permissions unchanged | open (Alex explicitly requested the reported changes and shorter prose; Taka's confirmation not recorded) | Alex / Alex, Dec 2 at 11:19:42.731 Boston; prose clarification at 11:23:36.994; Taka not recorded | Dec 2 | [Workspace unit](units/midpoint-workspaces.md); history below |
| D-58 | How should residents supply purpose and checks to the planner? | Optional fixed-list purpose; explicit coarse report separate from private save; duplicate protection and feed identity; resident-shared groups default, separate sample source, k=5 for screens/export/AI. Fixed reference comparisons and the open ODPT public no-store proposal remain separate | open (Alex explicitly authorized implementation; Taka's confirmation not recorded) | Alex / Alex, Dec 2 at 12:16:28.133 Boston; Taka not recorded | Dec 2 | [R9 unit](units/r9-grouped-checks.md#decision-log), [workspace unit](units/midpoint-workspaces.md#decision-log) |

*(D-11 and D-12 are unused.)*

## Decision log

### 2026-12-02 12:16:28.133 (Boston) — Resident purpose and explicit local reporting (D-58)

Alex requested a purpose dropdown and submissions feeding planner aggregation. The local class design now permits
explicit coarse reports, with source separation and k=5; it does not expose private saves or settle the ODPT public
report proposal. R2, R9a, R16 and §2.7 reflect this scope. Taka's confirmation is unrecorded; the detailed alternatives
and contract are in the [R9 decision log](units/r9-grouped-checks.md#decision-log).

### 2026-12-02 11:19:42.731 (Boston) — Apply the marked second-round interface feedback (D-57)

- **Request:** Alex said, “the 3 testers tested it again. make these changes.” The attached second report provides
  screenshots and requested edits, not per-task completion, timing or validation records. No new pass is inferred.
- **Authorized scope:** Remove the circled introduction shortcuts and scenario-purpose cards, retain their actual
  navigation/features, make action buttons consistently green, move Annaka context to the bottom, and extend
  supported Japanese/Roman-letter labels across resident and planner surfaces. Keep original data and exports.
  For the unmarked grouped-text screenshot, at 11:23:36.994 Boston Alex chose “Also shorten the explanatory text”; keep
  sample/check counts and suppression meaning, with longer explanations in expandable details.
- **Record:** D-57 records Alex's explicit implementation request; Taka's confirmation is not recorded, so it
  remains open without a new implementation gate. [Workspace details](units/midpoint-workspaces.md) identify the
  marked changes; current validation status remains in plan.md. Earlier feedback and decisions remain intact.

### 2026-12-02 08:12:36.265 (Boston) — Combine the street map with routes and stops (D-56)

- **Clarification:** Alex wrote, “what I meant was overlay the map on this routes and stops diagram. combine the
  2 diagrams”, with the separate displays in a screenshot. This explicitly authorizes the combined map; Taka's
  confirmation is not recorded, so D-56 remains open without an additional implementation gate.
- **Design:** Refine D-54's street context to locally served Leaflet 1.9.4, with GTFS route lines and neutral stops
  over OSM tiles in one EPSG:3857 view. Pan/zoom all layers together; retain attribution and the library licence.
  Tiles need internet access, load for ordinary viewing and are not prefetched for offline use. Failed tiles
  leave vectors visible; a coordinate-based SVG provides the no-JavaScript fallback.
- **Boundary:** No selected-journey overlay, outcome markers, private outing data, walking calculation or engine
  change. Earlier D-53/D-54/D-55 history remains intact. [Workspace details](units/midpoint-workspaces.md) and
  recording directions follow the combined view; validation status remains in plan.md.

### 2026-12-02 07:43:25.086 (Boston) — Use neutral product wording while retaining data provenance (D-55)

- **Authorization:** Alex requested a production-style visible interface without repeated class/demo/fictional
  wording, acknowledged the classroom demonstration, and planned to ask three testers again. The request
  authorizes this presentation change; Taka's confirmation is not recorded, so the register remains open.
- **Design:** Use reference outings and sample checks in the interface and AI explanations, with one small
  Sample data label beside generated statistics. Remove the global demo footer. Keep source details and evidence
  exports accurate; answer questions about generated origins honestly. Do not change data, calculation or access.
- **Record:** [Workspace design and detailed history](units/midpoint-workspaces.md); §2.7, R20's class display wording
  and D-55. Existing historical evidence is preserved. A planned repeat test is not a recorded result; current
  validation status belongs in plan.md.

### 2026-12-02 04:15:04.318 (Boston) — Include the expanded feedback scope within explicit bounds (D-54)

- **Authorization:** Alex selected “Include all suggestions now, including new data and AI recommendations” after
  the 04:06:16.673 request. The implementation follows that explicit authorization; Taka's confirmation is not
  recorded, so the register remains open. This records authorization, not joint acceptance or a test result.
- **Design:** Add bounded custom trip removal, shifts and copies; compare the two prepared scenarios and bounded
  single-trip shifts with fixed outing inputs. Code ranks measured effects; optional AI only explains the top
  comparison. Add attributed online street context and separately labelled official 2020 citywide census facts.
- **Boundary:** D-29 is extended only for the bounded candidates in §2.7. Full R17 search remains an ODPT candidate
  under open D-32. No real-resident benefit or operational-feasibility claim follows from these comparisons.
- **Record:** [Workspace design and detailed history](units/midpoint-workspaces.md); §2.7, §3 and D-29/D-54 updated
  in both languages. Older decision entries are retained. Current status remains in plan.md.

### 2026-12-02 04:06:16.673 (Boston) — Use the tester feedback to clarify the workspaces (D-53)

- **Authorization:** Alex explicitly requested the changes after reviewing the three testers' feedback, then
  included all suggestions at 04:15:04.318. Implementation is authorized; Taka's confirmation is not recorded.
- **Design:** Put ordinary summaries before technical evidence; clarify task labels, suppressed groups and fixed
  AI fallback; combine the planner views in Analytics while keeping their datasets distinct; format JSON exports.
  Reported task completion does not establish that the old screens were intuitive, and this redesign does not
  itself establish a new usability-test result.
- **Record:** [Workspace design and detailed history](units/midpoint-workspaces.md); §2.7 and D-53. The register
  remains open pending the unrecorded second confirmation; current status remains in plan.md.

### 2026-11-27 22:26 — Current status moves to plan.md; README for outside readers (D-51)

- **Question:** Taka pointed out that most of the README (millisecond timestamps, who checked what, internal codes,
  links to internal documents) is unsuitable for the professors, and asked whether status belongs in plan.md.
- **Considered:** keep status in a short README table; a new `docs/status.md`; a section of plan.md. plan.md
  already holds schedule, owners and remaining work, so no new file is needed.
- **Decided:** status and the developer notes move, unchanged, to plan.md "Current status"; the README is rewritten
  for outside readers. Taka approved and stated that Alex also approved.
- **Body changes:** §0 and §4 point to plan.md; register row D-51; CLAUDE.md rules; body pointers in plan.md, the
  unit docs and final-video.md. Decision-log entries that mention the README are not rewritten.

### 2026-11-26 13:39:01.651 — Alex reviews D-44–D-49

- **Question:** accept the prepared scenarios, Parley explanation/evaluation approach and k=5 fictional grouping?
- **Decision:** Alex explicitly agreed to all three questions. Record agreement on D-44–D-49; retain D-47 as open for Taka’s formal approval rather than inferring it from his review of a run.
- **Body changes:** approval fields in both register tables; scope and engine contracts unchanged.

Newest first. Old entries are not rewritten.

### 2026-11-24 13:49 — Fares and budget (R3c) designed; N3 evidence (D-43)

- **Question:** how should R3c report fares, and do older residents in Annaka get a bus pass?
- **Considered:** the feed (`fare_attributes`: ¥300, `transfers=0`; `fare_rules`: all four routes) and the city's
  pages, read on Nov 24: adult ¥300, child ¥150, preschool free, half price with a disability certificate; one-day
  pass ¥500, one month ¥5,000, three months ¥10,000; the 65+ discount coupons stopped selling on Dec 29, 2025; taxi
  vouchers (Annaka area 75+, Matsuida area 70+) are for ordinary taxis only; licence-return support (65+) gives the
  certificate fee and 12 × ¥500 taxi vouchers once. Not found: whether a driving-history certificate gives a bus
  discount (left unknown).
- **Decided:** D-43 (Taka and Alex, relayed by Taka). N3's evidence column gains the Annaka findings.
- **Body changes:** §1 N3 evidence; §5 row D-43.

### 2026-11-24 12:55 — Appointment times moved to Tier 1 (D-41)

- **Question:** the engine has no appointment time: it starts the activity on arrival (8:33) and ends it at 10:03,
  so the hand-checked Tomaru Danchi case (9:00–10:30, home 12:13) cannot be its test.
- **Considered:** (a) build appointment times now with R3a: the outward bus must arrive by the appointment, and the
  activity starts at the later of arrival and appointment; (b) wait for Tier 2 and hand-check a "start on arrival"
  version instead.
- **Decided:** (a); Taka and Alex agreed (relayed by Taka).
- **Body changes:** §4 tier table: "R2 appointment time" moves from Tier 2 to Tier 1; §5 row D-41.

### 2026-11-20 17:50 — Video in git, Alex's approvals, held-out cases (Taka and Alex)

- **Decided in the meeting:** (1) keep the midpoint video and slide in git; do not commit the Dec 3 video for now
  (D-18). (2) Alex agrees with D-08 (no walking limit in the class version) and D-36 (N18 is the planner's need).
  (3) Alex prepares the 5 held-out cases separately with Claude or Codex; hc-003–005 get their human check at the
  Nov 27 meeting, by either of us (D-21). The minimum transfer time in D-38 is still open.
- **Body changes:** register rows D-08, D-18, D-21 and D-36.

### 2026-11-20 17:42 — No walking limit in the class version, confirmed (Taka)

- **Question:** D-08 (Nov 18) said no walking limit in the class version, but R2 and the Nov 19 Dec 3 target still
  listed a walking limit and checked walking connections.
- **Decided:** confirm D-08. The resident chooses walking minutes at each end; there is no separate limit. A limit
  and checked walking connections come with calculated walking in ODPT (R3b option C). N4 is met through OR4.
  (Confirmed by Taka; Alex's approval not recorded.)
- **Body changes:** R2's class column, the carried-over note and register row D-08. No code change.

### 2026-11-20 17:35 — Tiers 1–3 by Dec 3, as the build order (Taka and Alex)

- **Question:** the Nov 20 agenda proposed a Dec 3 cut line (Tier 1 must, Tier 2 if time, Tier 3 as limits). What
  do we build by Dec 3?
- **Considered:** the cut line, with the resident AI moved into Tier 1; the hours (rough estimate 34–52 for all
  tiers, since judged too high by Taka); both working outside meetings with Claude Code.
- **Decided:** build all of Tiers 1–3 by Dec 3, in order (D-37, proposed by Alex, agreed by Taka). D-16 is
  superseded. Planner AI: P1 explain a comparison (Tier 2), P2 questions on the baseline (Tier 3).
- **Body changes:** §4 adds the build order table; D-16 marked superseded; register row D-37.

### 2026-11-20 17:18 — N18 is the planner's need (Taka)

- **Question:** N18 was written as the resident's wish to tell the town. Is the planner's wish to know the bigger
  need? What does Annaka actually do?
- **Considered:** Annaka's public transport plan (adopted Feb 26, 2026), the Nov 2023 resident survey, the May 2024
  workshops and the plan's public comment. The city asks residents where they cannot go, but only once per plan;
  the workshops drew 85 people, the public comment none, and the plan's indicators do not count failing outings.
  Routes were reorganised and Anna-car started citywide in March 2026.
- **Decided:** N18 becomes the planner's need (D-36, approved by Taka; Alex's approval not recorded). The
  resident's wish to tell stays in the use case, without evidence that residents would use an app.
- **Body changes:** §1 context adds Annaka's plan and the March 2026 reorganisation; N18 rewritten (stakeholder,
  use case, need, met today, evidence, weights 3 / 5); OR11 rationale and S4 actor reworded; register row D-36.

### 2026-11-20 17:08 — The revised build brief adopted (Taka and Alex)

- **Question:** adopt the proposal (`docs/build-brief-proposal.md`, commits 90b02bd, 4a8f358, 5a3a1ad) as the build
  brief, with one place per question and the new CLAUDE.md rules?
- **Considered:** keeping the old build brief with its R1–R9; the proposal, checked against the SDM core course's
  definition of a requirement (EM.411 Recitation 13).
- **Decided:** adopt it (Taka and Alex agreed; D-35). Values marked *(draft)* and register rows marked open stay
  open.
- **Body changes:** the whole body above was replaced by the proposal's §0–§5; the per-unit status column moved to
  README.md; the old body is in git history (commit 5a3a1ad and before). The entries below are unchanged.

### 2026-11-19 13:33 — Login stays in the class version (decided together)

- **Question:** the Nov 13 question "does the class version need login?" was replaced in Alex's Nov 19 commit by
  "accounts are final work" without Taka's agreement. Do we both agree?
- **Considered:** keep it (already built and tested; roles checked on the server, passwords hashed, so the Nov 18
  worry about a login that only looks real no longer applies; the proposal promised it), or drop it for Dec 3 to
  stay closer to the ODPT version.
- **Decided:** keep login and roles in the class version (Taka agreed at 13:33; Alex had decided it on Nov 19). The
  ODPT version stays public without login, as in plan.md. The detailed account design is still question 2 above.
- **Body changes:** none.

### 2026-11-19 03:57:50.209 — Midpoint workspaces authorized and implemented locally

Alex requested the original proposal's midpoint workflow before recording. The current body now distinguishes
its direct-bus slice from the full Dec 3 target; detailed decisions and evidence are in the
[workspace unit](units/midpoint-workspaces.md). Earlier scope decisions are retained.

### 2026-11-19 — Full proposal class scope confirmed for Dec 3 (decided by Alex)

- **Question:** should the earlier open scope questions still allow omitting proposal commitments?
- **Considered:** all five source documents, their class/ODPT distinctions, the case-count disagreement, and R9.
- **Decided:** work towards the full class-final proposal scope by Dec 3, as Alex directed. Keep all R1–R9
  identifiers and add the cross-cutting acceptance checks explicitly. Use 20–30 cases as the working target to
  cover the stricter sources. This does not claim completion or assume additional hours from either collaborator.
- **Body changes:** expanded R2, R3 and R5–R8; added the full-target section and missing units; replaced the old
  scope-reduction questions with implementation and allocation questions. The earlier decisions remain unchanged.

### 2026-11-18 17:36 — R9: the planner sees grouped checks from fictional resident submissions (decided, for Dec 3)

- **Question:** for the class final, should the planner also see what residents enter, without real data?
- **Considered:** the proposal keeps it optional for the class version (Solution Flow 13–15) and says the planner
  must not depend on it. Earlier today it was listed only as an option after the midpoint (plan decision log, 17:14).
- **Decided (Alex, in the Nov 18 meeting):** yes, for Dec 3. Fictional submissions only. Group coarsely before
  keeping anything; withhold or merge small groups; label counts as checks, not residents or demand; keep it apart
  from the test-outing results; a resident's own outing is never shown to the planner. "Store real personal data"
  and "measure actual demand" stay in "What it will not do".
- **Open:** who builds it and when; it adds to the hours question (plan decision log, 16:50).
- **Body changes:** section 1, new R9; section 5, new unit.

### 2026-11-18 16:36 — The 1.125 proposal documents compared with the current build (open)

- **Question:** Alex is preparing the 1.125 submission from five documents in the course's Drive folder
  (proposal.pdf, proposal.pptx, Life_Without_Driving_Flows.pptx, P2 - Solution Flow.docx, P2 - Solution Flow
  Q&A.docx, all dated Oct 29). Do they contradict what we are building now?
- **Found — where they agree:** an outing is origin → one destination → time there → return; code calculates and AI
  explains; the four result kinds; missing data is never "no service"; source, retrieval date and service dates are
  kept; Python and SQLite; test outings are ours, with hand-checked answers and a held-out subset. The `outings/`
  files drafted on Nov 18 match "each case has a date, origin, destination, visit duration, return/walking limits,
  manually checked result + sources".
- **Found — where they differ:**

  | # | The documents (Alex's proposal) | This brief, plan.md and the code | Weight |
  |---|---|---|---|
  | 1 | Midpoint (~Nov 19): working engine + both workspaces (resident and planner), role checks, baseline map. The Solution Flow: "demonstrate the complete form → calculation → planner workflow" at the midpoint | Midpoint shows command output only. No screens, roles or map | High. The video must explain what changed from the proposal. A wireframe could help |
  | 2 | Accounts and role checks are class core. A pass condition: UI, API and AI-tool tests block other users' private data | Question 1 below ("Login") is open | High. The proposal already commits to it |
  | 3 | AI explanation and a 20-prompt evaluation are class core ("1.125 core – … AI evaluation") | R8 is "to decide" or a stretch goal | High |
  | 4 | At most one transfer each way, and walking connections (class scope) | Direct buses only, no walking | Medium. Following the proposal, transfers and walking are needed before the class final |
  | 5 | Fares and a budget limit in the input and the result | R2 has no cost. The engine does not handle fares | Medium |
  | 6 | Number of hand-checked cases: proposal.pdf says 20–30, proposal.pptx says 10–15 | Question 3 below: start with five, grow toward 20–30 | Medium. The two proposal files disagree; the pptx was edited later (Oct 29 14:11; the pdf 10:44) |
  | 7 | FastAPI, pandas, RAG + LLM, a map (Leaflet or Google Maps) | Python standard library and SQLite only; stack "to be confirmed" | Low. The video names only what we actually use |
  | 8 | Planner map, batch runs, 3–5 destinations | No map in this brief; one origin–destination pair so far | Low to medium. Scope for the final |
  | 9 | If a case starts at a bus stop, say so; home-to-home needs a checked walking link | Our outings start and end at a bus stop | Low. Say "from the stop" in the result or the outing file |

- **Considered:** today's command, tests and outing files can go ahead; nothing conflicts. Small addition: the
  city's KS timetable PDF as the source in the outing files.
- **Decided:** nothing yet. To settle with Alex: how the midpoint video explains the gap (1); login (2) and AI
  evaluation (3), which change this brief's requirements and section 6.
- **Body changes:** none yet.

---

# 開発の方針（Build Brief）

授業版（12/3）と ODPT 版（1/11）について、何を、誰のために、なぜ作るか。日程・担当・時間と今の状態は
[plan.md](plan.md) にある。[README](../README.md) は外の読み手向け。英語が先、日本語が後。食い違いがあれば両方を直す。2026-11-20 に採用（D-35）。*（下書き）* の値はこれから
合意する。

## 0節 置き場所

| 問い | 唯一の置き場 |
|---|---|
| どう動かすか。外の人向けに何であるか | README.md（内部の状態や経緯は書かない） |
| 今何が動くか（今の状態） | plan.md「今の状態」（今の状態の唯一の置き場） |
| 何を、誰のために、なぜ作るか。授業か ODPT か | build-brief.md（このファイル） |
| いつ、誰が、何時間 | plan.md |
| 各部分をどう作るか | docs/units/（設計の詳細と詳しい経緯） |
| AI に何を頼んだか | docs/prompt-log.md |

## 1節 文脈、ステークホルダーとニーズ

**システムの文脈。** 対象のシステムは、群馬県安中市で、予定した日帰りの外出が市の路線バス（あんバス。GTFS に入っているのは4路線、
3節）の公表された時刻表の上で成り立つかを確かめるもの。境界の内側：時刻表のデータ、判定、結果とその説明、担当者による時刻表の変更の
比較。外側：バスの運行、予約、鉄道、タクシー。ODPT 版は、データがあればオンデマンドを加える。安中市は、令和8〜12年度の地域公共交通計画のもとで、
2026年3月から路線バスと乗合タクシーを再編し、同時に AI 新交通「あんなカー」を市内全域で始めた（[計画の概要版](https://www.city.annaka.lg.jp/uploaded/attachment/20228.pdf)）。公共交通の
圏域の外に住む人は約3割。移動の78%が自動車、バスは0.1%（概要版。出典は平成27年度群馬県パーソントリップ調査）。これらは過去の
計画資料の数値で、現在の測定値ではない。担当者向けの別枠の市の背景には、2020年国勢調査の人口と通勤・通学の人数を使う（3節、D-54）。
1年分の国勢調査から人口の傾向や典型的な住民の1日は決められず、これらの合計はバス需要でもない。

根拠は公開資料だけで、住民や担当者には聞き取りをしていない。「仮定」は根拠がまだないもの。use case は説明のための架空の例。
「今の充足」は、今ある手段（市の時刻表、経路検索のサービス）についての私たちの評価で、「未評価」は確かめていないもの。重みは 0〜5
*（下書き）*。授業版は先生が、ODPT 版は審査員が評価するので、重みが違う。**必須**と書いたニーズは満たすか満たさないかで、点に関係なく、
ほかのニーズと引き換えにしない。

| ID | ステークホルダー | use case（架空） | ニーズ（解決策に依らない） | 今の充足 | 根拠 | 授業の重み | ODPT の重み |
|---|---|---|---|---|---|---|---|
| N1 | 運転をやめた住民 | 朝、駅の近くで買い物をして、昼までに帰りたい | 行って、用事を済ませ、その日のうちに帰れるか知りたい | 一部：市は路線ごとに時刻表を出しているが、行きと帰りは手で組み合わせる。経路検索のサービスにあんバスが入っているか：未評価 | 統計局：免許を持たない高齢者の5割近くが移動に不便、特に病院（[r4_case07](https://www.stat.go.jp/dstart/case/pdf/r4/r4_case07.pdf)。元調査の年は未確認）。大仙市の乗合タクシー利用者アンケートの自由記述：病院が混むと 11時の帰りの便に間に合わない、帰りのバスが 12時まで無い（[PDF](https://www.city.daisen.lg.jp/uploads/contents/archive_0000001524_00/03_H30_noriai.pdf)） | 5 | 5 |
| N2 | 住民 | 10時に1時間ほどの通院の予約がある | 決まった予約の時刻を守る（通院など） | 低い：帰りの便と予約の終わる時刻を結びつけるものがない（私たちの評価） | 上の大仙市の自由記述（帰りが通院の終わる時刻に左右される） | 4 | 4 |
| N3 | 住民 | 行くか決める前に運賃を知りたい | 外出にいくらかかるか知りたい | 一部：あんバスの運賃は公表されている。外出全体の額は手で足す | 内閣府 R3：車の代わりにタクシーだと過疎地で年約50万〜229万円（モデル試算）（[PDF](https://www8.cao.go.jp/koutu/chou-ken/r03/kourei/pdf/file1.pdf)）。逆に、大仙市で「料金を安く」は 4.1%。費用は主張ではなく軸として扱う。安中市（11/24 確認、D-43）：1回乗るごとに300円で乗り継ぎ割引はなく、乗り換えのある往復は現金で1,200円。1日券は500円。65歳以上の敬老割引回数券は2025年12月で終わり、高齢者にバスのパスは配られていない。市の支援はタクシー券（安中地域は75歳以上）で、あんバスには使えない（[運賃と乗り放題券](https://www.city.annaka.lg.jp/page/2441.html)、[運賃改正](https://www.city.annaka.lg.jp/uploaded/attachment/17177.pdf)、[タクシー券](https://www.city.annaka.lg.jp/page/1909.html)） | 3 | 3 |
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
| N18 | 町の交通担当者 | 2026年3月の再編のあと、計画の次の見直しより前に、住民がどの外出をできなくなったかを知りたい。住民がそれを知らせる | 計画の見直しの間にも、住民がどの外出をできずにいるか、なぜかを知りたい | 低い：市民意向調査は計画ごとに1回（2023年11月、2,002人を抽出、918票、「行きたいけど行けない場所」を質問）。ワークショップは2024年5月に計85人（松井田は0人）。計画のパブリックコメント（2025年11〜12月）は意見0件。計画の指標はまとめた数（利用者数、満足度、カバー率）で、できない外出を数えるものはない | 安中市地域公共交通計画、2026/2/26 策定、令和8〜12年度、最終評価は R12 年度（[計画の概要版](https://www.city.annaka.lg.jp/uploaded/attachment/20228.pdf)）。[2023年の市民意向調査](https://www.city.annaka.lg.jp/uploaded/attachment/18105.pdf)。[2024年のワークショップ](https://www.city.annaka.lg.jp/uploaded/attachment/14094.pdf)。[パブリックコメント](https://www.city.annaka.lg.jp/uploaded/attachment/20227.pdf)。江津市（N8 と同じ）。住民がアプリで知らせるか：根拠なし（仮定） | 3 | 5 |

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
| OR11 | 外出が成り立たないとき、システムは住民がそれを担当者に知らせられるようにしなければならない。 | N18、N7 | ODPT | 計画の見直しの間にも、どの外出が成り立たないかを担当者が知れる（N18）。公開版ではデモだけ（R11c） |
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
| S4 | 知らせて直す（デモ） | 時刻表の再編のあとの町の交通担当者。報告は外出が成り立たない住民から届く | 住民が「町に知らせる」を押す → システムは送るはずの報告（外出、妨げている条件、データの版、任意の年代と目的）を見せ、デモで何も送らず保存もしないと示す → 担当者が同梱の架空の報告を、地域・時間帯・目的・年代ごとにまとめて開く → 最善の [k] 本の便のずらし方を求める → それで解決する報告、壊れる成り立っていた外出、運行の前提を見る → R6 の変更として当てる | 担当者が、公表された時刻表と示した前提の上で、最も多くの報告を解決する変更を示せる | OR11、OR12、OR7、OR8 | ODPT。まだない |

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
| R2 | 機能 | システムは、外出1件を受け取らなければならない。出発と目的地の停留所、日付、用事の時間帯または予約時刻と所要時間、帰宅期限、両端の徒歩、乗り換え上限、予算、固定一覧からの任意目的を含む。 | OR1、OR3、OR4。N1〜N5 | T | 目的地1件（D-26）、徒歩上限なし（D-08）。目的は報告用で経路条件ではない（D-58） | 目的地を複数にするか未決（D-26） |
| R3a | 機能 | 外出を判定するとき、システムは、用事の始まる前に着く行きの便と、用事の終わった後に出て帰りの期限までに着く帰りの便を、片道1回までの乗り換えで探さなければならない。 | OR1。N1、N2、N11、N12、N14 | T | する | する |
| R3b | 機能 | システムは、与えられた家側と目的地側の徒歩の分数を、行きと帰りの両方に足さなければならない。 | OR4。N4、N1 | T | する（与えた分数、D-09） | ほこナビが安中市を覆っていれば計算 |
| R3c | 機能 | システムは、各便の運賃を公表された運賃から出さなければならない。公表がなければ不明と出す。 | OR3。N3 | T | 望ましい | 未決 |
| R4a | 機能 | システムは、外出1件ごとに状態をちょうど1つ返さなければならない：時刻表上は成立／適した便なし／判定できない。 | OR1。N1、N9、N12 | T | する | `potentially_works_with_on_demand` を足す（R12） |
| R4b | 機能 | 状態が「時刻表上は成立」でないとき、システムは最初に満たされなかった条件を示さなければならない。 | OR2。N1、N7 | T | する（D-10） | 未決（すべての理由か） |
| R5a | プロセス | プロジェクトは、手で確かめた参照の外出 [N] 件でエンジンを検証しなければならない。そのうち [M] 件は、エンジンを固めるまで見ない。 | OR10。N9、N11、N14 | I | [N] は作業上の目標20〜30。11/20 には15件（未見5件）を提案 | 同じセットを、提出時の時刻表で照らし直す |
| R5b | 機能 | システムは、参照の外出の結果を、版のついた基準として保存しなければならない。 | OR7。N7、N8 | T | する | する |
| R6 | 機能 | 担当者が決めておいた変更、または上限内で入力した時刻表の変更（D-54）を当てたとき、システムは参照の外出それぞれを、基準と比べて改善・悪化・不変・未解決に分けなければならない。 | OR7。N8、N7、N12 | T | 用意した変更2通り以上に、上限内の入力による変更と候補の順位づけを加える（D-54） | する |
| R7 | 品質 | システムは、どの結果にも、使った前提、データの出典、取得日、有効期間を示さなければならない。 | OR8。N9、N14 | T | する | する |
| R8a | 機能 | システムは、各結果を平易な言葉で説明し、使ったデータを示すか、不確かな点を述べなければならない。 | OR2、OR8。N1、N5、N9 | A（[P] 問） | する | 未決 |
| R8b | 品質 | 説明が出せないときも、システムは結果とその理由を示さなければならない。 | OR1。N9 | T | する | する |
| R8c | 機能 | システムは、結果についての追加の質問に、その結果と示したデータだけを使って答えなければならない。 | OR8。N5、N9 | A（[P] 問） | する | 未決 |
| R9a | 機能 | システムは担当者に、住民が明示的に共有した判定を地域・時間帯・目的でまとめ、生成サンプルと分け、人数でなく判定件数と表示しなければならない。 | OR7。N7、N8 | D | ローカルの明示報告と別の120件サンプル。k=5（D-58） | 同梱架空報告と任意年代は公開版の未決案（D-31、D-34） |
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
| R16 | 機能 | 住民が計算済み外出を明示的に共有したとき、システムは地域・目的・出発時間帯・結果・データ版の粗い報告を作らなければならない。詳しい失敗報告と年代はODPT候補。 | OR11。N18、N7 | T | ローカル集計のみ、3結果を対象、年代・生の外出は公開しない（D-58） | 詳しい保存しないプレビューは未決（R11c） |
| R17 | 機能 | *（候補）* 成り立たない外出の集まりと、1本あたり [s] 分以内のずらしを [k] 本までという上限が与えられたとき、システムは、公表された時刻表の上で最も多くの外出を成り立たせるずらし方を選ばなければならない。 | OR12。N8、N12、N14 | T（小さい [k] では全探索と照らす） | しない | する（D-32） |
| R18 | 機能 | *（候補）* 選んだ変更の組ごとに、システムは、解決する外出、壊れる成り立っていた外出、使った運行の前提を示さなければならない。 | OR12、OR8。N8、N9 | T | しない | する |
| R19 | プロセス | *（候補）* プロジェクトは、架空の報告を、公開資料にもとづく記録した手順で作らなければならない。 | OR12。N9、N13 | I | しない | する |
| R20 | 制約 | *（候補）* システムは、生成した報告の集計を示す場所でその由来を明示し、根拠にも由来を残さなければならない。 | OR8。N9 | T | する（R9a）。生成した統計のそばに「Sample data」と小さく表示し、由来を残す（D-55） | する。架空データによる実演と表示 |

**トレースの確認。** どの OR にも R が1つ以上ある（OR1：R2、R3a、R4a、R8b・OR2：R4b、R8a・OR3：R2、R3c・OR4：R2、R3b・
OR5：R10・OR6：R12・OR7：R5b、R6、R9a、R15a・OR8：R1、R7、R8a、R8c、R15b・OR9：R9b、R11b、R14・OR10：R5a と README の単位・OR11：R16、R11c・OR12：R17、R18、R19）。
どの R も OR にトレースする。例外は R11a で、N17 から直接来る（制約）。合意したら、これをコードのテストで確かめるとよい。

**11/19 の 12/3 の目標から引き継いだこと（もとは plan.md）。**

- **文書間の差：** `proposal.pptx` は手で確かめる外出を10〜15件、`proposal.pdf`・フローのスライド・Word 文書は20〜30件としている。
  これは外出の件数で、ソフトウェアのテストの件数ではない（R5a の [N]）。
- 時刻表と予約の時刻は日本の現地時刻。固定路線で成り立たなくても、未評価のあんなカーは含まないので、車なしでは外出できないと
  断定するものではない。
- 11/19 の目標には次もあった：目的地3〜5件（今は D-26 で1件）、確かめた徒歩の接続（D-08：ODPT、R3b の C）、はっきり表示したテスト用の
  データ更新（R1）、移動に重要な事実を作らない AI の評価20問（R8a・R8c の [P]）、代理の利用者3人が主な操作を終える（M6）、
  別の学生が同じデータの写しからデモを動かす（M7）。どれを12/3 の線引きに残すかは D-16。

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
| R6 時刻表の変更を比べる | 基準の写しに決めた変更を当てる | 担当者が入れた変更 | 成り立たない外出を最も多く直す変更を探す（R17。D-32 は未決） | A と上限内の B。D-54 の少数の候補を順位づけするが、C 全体ではない | A か B。D-32 を採れば C |
| R6 変更の効果を示す | 成り立つテスト用の外出と判定の件数の変化 | ＋ 行けるようになる住民の推定の変化（人口のモデルが要る） | — | A | 未決（D-27） |
| R8 結果を説明する | 理由コードからの定型文 | 定型文 ＋ 出典つきの AI | ~~自由な AI の回答~~（R7） | B | A か B（未決） |
| R9 住民の判定をまとめる | 粗い集団ごとの件数 | 地図の上で集団ごとの件数 | ~~1件ずつの記録~~（R14） | 未決 | 未決 |
| R12 オンデマンドを扱う | しない | オンデマンドなら成り立つかを示す | ~~予約する~~（D-30） | A | データがあれば B |
| R15 担当者に見せる | 表 | 地図と表 | 地図・表・根拠の出力 | C | C |
| R16 外出を知らせる | しない | 住民が明示的に報告を共有する | アプリの「町に知らせる」。何も送らず保存しないデモ（R11c） | B：粗いローカル集計のみ（D-58） | C（町の窓口へ写す・印刷する案を含むBは未決） |
| R17 変更を選ぶ | 貪欲法：最も多く直すずらしを足すことを繰り返す | [k] 本までのずらしの組をすべて調べる | 整数計画（ソルバーのライブラリが要る） | — | A。小さい [k] では B と照らす |
| R17 何を変えてよいか | 既存の便を [s] 分以内でずらす | ＋ 1便足す | ＋ 路線を変える | — | A（B は後で） |

**品質と制約、それぞれの版での満たし方：**

| 要件 | 何を外すか、何を求めるか | 授業 | ODPT |
|---|---|---|---|
| R5a 検証（プロセス） | どの選択肢も、手で確かめた外出と照らせること | [N] 件、未見 [M] 件 | 提出時に照らし直す |
| R7 結果に出典を示す | 出典を示せない回答（R8 の C）を外す | する | する |
| R10 やさしい・代理の利用 | 支援者のフォーム（R2 の C）と、平易で大きな文字を求める | 英語の画面とローマ字の切り替え（D-13）、両画面で一貫した名前の読み（D-57） | 日本語の画面 |
| R11 無償で公開 | 手元だけのデモとアカウントを外す | —（手元のデモ） | 公開のウェブサイト。ログインなし（D-17）。何も保存しない |
| R14 外出は本人だけ | 1件ずつの記録を見せること（R9 の C）を外す | 架空のアカウント、サーバーで確かめる（D-17） | 何も保存しないので満たす（R11） |
| R11c 知らせるのはデモ | 公開版で報告を送ること・保存することを外す（R16 の C はデモになる） | — | デモの画面。何も送らず保存しない |
| R20 生成したデータの由来 | 生成した報告を表示する場所で由来を示す | R9a の統計のそばに「Sample data」、由来も保持（D-55） | R9a、R16、R17 の画面で架空データによる実演と表示 |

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

**下書きの行列から読めること**（確かめる仮説で、結論ではない）：

- **授業の優先：** R3a（経路）、次に R4 と R5、その次に R6。**ODPT の優先：** R3a、次に R1（対象データの条件を担う）、R4 と R12
  （オンデマンド）、その次に R10（やさしい利用）。
- **両方で低い：** R8（AI）と R9（判定のまとめ）。時間が足りないとき、最初に話し合う対象。
- **R11 と R1 は必須の N17 を満たす**ので、点に関係なく ODPT では必要。
- **R14（プライバシー）は、授業版では架空のデータで満たすので点が低い。**それでも制約であることは変わらない。
- **穴：** N16（来訪者）に要件がない。D-28 で決める。R3 を分けたことで、N3（費用）に強いつながり（R3c）ができた。

### 2.7 担当者の操作と範囲を限った候補（D-53、D-54）

**わかりやすさ（D-53）。** Analytics は参照の外出と架空の判定のまとめを1つの画面に置き、それぞれ異なるデータであることを表示する。
平易な要約と操作名を先に示し、技術的な根拠は開いて読める詳細に置く。k=5 未満のまとまりは隠すのであり、需要がゼロという根拠ではない。
表示が空になる理由と、より大きなまとまりを選ぶ案内を示す。AI の代わりに定型文を使った場合はその旨を表示し、計算結果は引き続き示す。
ダウンロードする JSON は字下げして読みやすくする。住民が保存した個人の外出は、担当者のデータと分けたままにする。

**画面の表現（D-55）。** 固定した比較用の集合は **Reference outings**、生成した記録は **sample checks** と、通常の製品の言葉で
示す。ナビゲーション・フォーム・結果文で授業・デモ・架空という表現を繰り返さず、全ページ共通のデモのフッターも置かない。
生成した統計のそばには小さく **Sample data** と表示する。ダウンロードする根拠、出典の詳細、文書には実際の由来を残す。
AI も同じ中立的な言葉を使い、生成した記録かと聞かれたら事実どおり答える。表示だけの変更で、データ・計算・権限やローカル
アプリの制限は変えず、運用中の公開サービスであると主張するものでもない。

**2回目の意見（D-57）。** 担当者の導入文の下で丸く囲まれたショートカット行と、2つのシナリオの目的カードを外す。主なナビゲーション、
参照・集計の節、準備済みシナリオを実行する操作は残す。ダウンロード、サインアウト、地図の拡大・縮小を含め、操作ボタンを緑色で統一する。
市の公式背景は説明、根拠の出力、版・出典の詳細より後の本文の最後に置く。Area patterns の説明を短くし、サンプル・人数でなく判定件数で
ある表示、件数、少数を隠す閾値を残す。割合と非表示の詳しい説明は開ける詳細へ移す。既存のローマ字モードでは、対応する読みがある
日本語名に同じローマ字を併記し、保存した外出、担当者の選択肢、変更比較、候補、集計の名前、AI・定型の説明まで両画面で統一する。
これは読みであって創作した英訳ではない。元の名前、識別子、出力データを保持し、読みがない場合は元の表記を残す。
アプリで定めた6つの地域名の読みは、特定の GTFS 停留所のカナ全体を照合してから作るもので、地区の公式な英訳ではない。
配置と名前の表示だけを変え、計算と権限は変えない。

**目的と明示的な報告（D-58）。** 住民フォームでは通院・買い物・用事・余暇・その他・回答しないを選べる。目的は任意で経路計算は変えない。
確認済みの結果に **Share with planner** を設け、個人用保存とは別に粗い報告を確認して共有する。住民権限・CSRF・変わっていない署名済み入力を
検証し、結果はサーバーで計算する。報告保存は地域・目的・出発時間帯・結果・フィード識別と、内部の所有者・重複防止ダイジェスト。
正確な停留所・外出日・旅程全体・アカウント識別は担当者に見せない。明示的な出発停留所対応で6地域を割り当て、その他は未割当とする。

Area patterns の既定は選択フィードの共有判定で、生成サンプル120件は別に選べる。両方で k=5 を適用し、画面・出力・AIには表示群、
その群の合計、非表示群数だけを渡す。同じアカウントの同じ入力の再送で件数を増やさない。個人用保存だけでは共有せず、共有しても参照基準や
時刻表比較には追加しない。認証つきローカル授業版であり、市への送信や人数の計測ではない。未決のODPT公開版の保存しない報告案
（D-31/D-34/R11c）とは別。詳細は [R9の単位](units/r9-grouped-checks.md)に置く。

**Timetable changes と Find options（D-54）。** 担当者は公表された1便を除く、同じ日の範囲で前後60分までずらす、または選んだ曜日区分へ
複製する。複製先はフィードの有効期間内に既存の運行がある日だけで、祝日などの運休日に新たな運行を作らない。比較では外出条件と保存した
基準を固定し、変更はメモリ上にだけ当てる。

Find options は、用意した2つのシナリオに、選んだ1便を5分刻みで前後にずらす候補を加えて比べる。ずらす上限は前後30分まで選べ、
候補は最大14通り、参照の外出は最大16件。改善する外出が多い順、次に悪化が少ない順、同点ならシナリオ ID の順にコードが並べる。
未解決は別に報告し、効果には数えない。任意の AI 説明を明示的に求めると、最上位の比較だけを説明する。AI は候補を選んだり、入力や
時刻表を変更したりしない。この限定した順位づけに限って、D-29 の当初の授業版の除外範囲を広げる。R17 の最適な変更の探索全体を満たす
ものでも、D-32 を決着させるものでもなく、実在の住民への効果や、運転手・車両・費用・運行上の実現可能性を示すものでもない。

**地理と統計の背景（D-54、D-56で具体化）。** 1つの Leaflet 地図で、公開 GTFS の路線と中立の停留所の印を、出典つきの
OpenStreetMap の街路に重ね、投影法と移動・拡大を共有する。Leaflet 1.9.4 の JavaScript と CSS は BSD 2-Clause ライセンスと
ともにローカル配信し、街路タイルにはネット接続を使う。タイルが読めなくても線と点は残り、JavaScript が使えなければ座標に基づく SVG を表示する。
地図は市内交通の完全な網羅、選択した旅程、成立・不成立の印を示すものではない。タイルへの要求は公開地図の範囲で、個人の外出入力は
送らない。出典を見える位置に残し、一括取得やオフライン用の先読みはしない。別枠で2020年の市全域の国勢調査の人口・通勤通学を、年・地域・出典つきで示す。
現在の移動、バス乗客数、小地域の需要の重み、生成した住民の記録とは区別する。詳細と指示の経緯は[画面の単位](units/midpoint-workspaces.md)、
今の状態は plan.md に置く。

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
| 安中市2020年国勢調査の背景 | 市の[第4次男女共同参画計画5頁](https://www.city.annaka.lg.jp/uploaded/attachment/10798.pdf#page=10)、[都市計画マスタープラン11頁](https://www.city.annaka.lg.jp/uploaded/attachment/17073.pdf#page=11) | 数値の事実を出典つきで転記。市の原資料には[著作権の条件](https://www.city.annaka.lg.jp/site/userguide/6997.html)があり、オープンライセンスとはみなさない | 人口54,907人、65歳以上19,753人、市外への通勤・通学12,047人、市内への通勤・通学8,831人。2020年、人数、全交通手段であり、1日の移動回数や現在のバス需要ではない。`data/context/annaka.json` に年・出典・範囲を置き、架空の外出とは分ける。 |
| 統合した街路地図の背景 | [OpenStreetMap](https://www.openstreetmap.org/) と [Leaflet 1.9.4](https://leafletjs.com/reference-1.9.4.html) | © OpenStreetMap contributors。[出典表示とライセンス](https://www.openstreetmap.org/copyright)。[Leaflet ソース](https://github.com/Leaflet/Leaflet/tree/v1.9.4)、BSD 2-Clause | 1つの地図で GTFS の線と点を街路タイルに重ねる（D-56）。ライブラリはローカル配信。オンラインのタイルは[利用方針](https://operations.osmfoundation.org/policies/tiles/)に従い、オフライン用の先読みはしない。タイル失敗時も線と点を残し、JavaScript なしでは SVG を使う。 |
| *（ODPT、R12 なら）* あんなカーの GTFS-Flex | 要確認 | 要確認 | 安中市の分はあるか |
| *（ODPT、R3b の C なら）* ほこナビ | 要確認 | 要確認 | 安中市を覆っているか |
| *（ODPT、R16〜R19）* 架空の住民の報告 | 私たちが作る（R19） | 私たちのもの。架空 | すべての画面で表示する（R20）。本物の個人データはない |

使わないもの：ODPT の JR 東日本のデータ（チャレンジ限定のライセンス。信越本線が入っているかもわからない）。

## 4節 単位

単位は、それだけで作って確かめられるかたまり。R はシステムが何をしなければならないか、単位はそれをどう作るか。
各単位の状態は plan.md の「今の状態」にある。

| 単位 | R | テストと証拠 | 担当 | 詳細 |
|---|---|---|---|---|
| リポジトリ、README、AI ツールへの指示 | — | ほかの人が README から動かせる | Alex | README |
| 時刻表の取り込み | R1、R7 | `test_gtfs_import`、`test_fetch_gtfs` | Taka | units/r1-gtfs-import.md |
| 判定エンジン | R2、R3a〜R3c、R4 | `test_journey`、`test_check_outing`。hc-001・hc-002 は手で確認済み | Taka | units/r3-journey-check.md |
| 参照の外出セットと基準 | R5 | `test_reference_outings`、`test_baseline` | ふたり | units/midpoint-reference-checks.md |
| 住民と担当者の画面、結果カード | R2、R4、R7、R10、R15 | `test_web`、`test_midpoint_web`、`test_map` | Alex | units/midpoint-workspaces.md |
| アカウントと権限 | R14 | `test_access`、`test_web_security` | Alex | units/midpoint-workspaces.md |
| シナリオ比較 | R6 | — | 未定 | — |
| 出典つきの AI の説明と評価 | R8 | 20問の評価 | 未定 | — |
| 架空の住民の判定のまとめ | R9 | — | 未定 | — |
| ODPT の公開版 | R11（R10、R12、R3b の C） | — | 未定 | — |
| 知らせる機能と変更の探索（ODPT） | R11c、R16〜R20 | — | 未定 | — |

**12/3 までに作る順番（D-37）。** 3つの段階をすべて 12/3 までに、この順に作る。前の段階が動いてから次に進む。区切りの日付は
plan.md にある。

| 段階 | 見せられるようになること | 要件 |
|---|---|---|
| 1 | 住民が外出を確かめ（乗り換え1回、予約の時刻、運賃つき）、結果について AI に聞ける。担当者は時刻表の変更を当て、どの外出が助かり、どれが困るかを見る。未見のケースで確かめてあり、README から再現できる | R3a、R2 の予約の時刻（D-41）、R3c、R8a〜R8c（住民）、R5a（[N] = 15、[M] = 5、hc-003〜005 を含む）、R5b、R6（変更2通り）、M7、最終の動画 |
| 2 | ＋ AI が担当者に時刻表の比較を説明する。結果を根拠つきで出力できる | R6 の結果への R8a（担当者 P1）、R15b、[P] = 10 での R8 の評価 |
| 3 | ＋ 担当者が架空の住民の判定のまとめを見て、結果について AI に聞ける。ケースを増やし、AI の評価を広げ、代理の利用者で試す | R9a、R9b、R5a（[N] = 20〜30）、基準への R8c（担当者 P2）、[P] = 20 での R8 の評価、M6（代理の利用者3人） |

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
| D-08 | 授業版の徒歩の入力 | 1項目、0／5／10／15。**徒歩の上限なし** | 採用、11/20 に確定：授業版は徒歩の上限なし。上限は ODPT で徒歩を計算するときに入れる（R3b の C）。1項目 → 2項目は D-09 | Claude Code／Taka（11/18）。11/20 に Taka と Alex が確定 | 11/18、11/20 | r3、17:51。下の経緯、2026-11-20 17:42 |
| D-09 | 両端で同じ徒歩の値を使うか | 家側と目的地側の2つの値。それぞれ行きと帰りに使う | 採用 | Claude Code／Taka | 11/18 | r3、21:10 |
| D-10 | 動画で「最初の理由だけ」を言うか | Risks に残す。エンジンがすべての理由を出すかは未決 | ひとまず採用 | Claude Code／Taka | 11/18 | r3、22:06 |
| D-13 | バス停名のローマ字 | 授業のデモ用の切り替え。既定と ODPT ではなし | 採用 | Taka／Taka | 11/18 | plan、17:26 |
| D-14 | 担当者が架空の住民の判定を見る（R9） | する。12/3 向け、架空だけ、まとめて | 採用 | Alex／Alex（11/18 の会議、Taka も同席） | 11/18 | build-brief、17:36 |
| D-15 | 動画の前に、プロポーサルの中間の画面を作るか | 作る：ログイン、役割、地図、保存した基準 | 採用 | Alex／Alex（Taka は記録なし） | 11/19 | plan、03:57 |
| D-16 | 12/3 までにプロポーサルの全範囲か | する。作業上の目標は20〜30件 | D-37 で置き換え | Alex／Alex | 11/19 | plan と build-brief、11/19 |
| D-17 | 授業版にログインを入れるか。ODPT は | 授業：入れる（架空、サーバーで確かめる）。ODPT：ログインなし | 採用 | Alex／Taka と Alex | 11/19 | build-brief、13:33 |
| D-18 | 中間の動画とスライドをリポジトリに入れるか | 中間の動画とスライドは git に残す。12/3 の動画は当面コミットしない | 採用（11/20） | Alex／Taka と Alex | 11/19、11/20 | plan、08:01。下の経緯、2026-11-20 17:50 |
| D-19 | 担当者のデモ用の「phantom」な架空の入力 | 案のみ | 未決 | Alex／— | 11/19 | plan、03:40 |
| D-20 | 範囲と作業時間 | 作業計画の議題にまとめる：時間、分担、意思決定の方法 | 未決 | Taka／— | 11/18、11/19 | plan、16:50 と 14:16 |
| D-21 | 参照の外出 | 5件。hc-003〜005 は 11/27 の定例で人が確かめる（どちらでもよい）。未見の5件は Alex が別に用意する（Claude か Codex と） | 採用 | Alex／Taka（11/19）。Taka と Alex（11/20） | 11/19、11/20 | 照合記録、plan 14:16。下の経緯、2026-11-20 17:50 |
| D-22 | リポジトリの公開 | このリポジトリではなく、きれいな写しを公開する | 採用 | Claude Code／Taka | 11/17、11/19 | plan |
| D-23 | どの時刻表データを使うか | GTFS データリポジトリのあんバスの GTFS。ODPT の JR 東日本は使わない | 採用 | Claude Code／Taka | 11/13 | build-brief 3節 |
| D-24 | データの「3/2」と PDF の「6/1」 | 種類の違う日付で、食い違いではない。両方を書く | 採用（確認済み） | Claude Code／Taka | 11/19 | 照合記録、14:16 |
| D-25 | ODPT を仕上げる日 | 1/7 までに仕上げる（Taka は 12/19〜25 と 1/8〜10 は不在） | 採用 | Taka／Taka（Alex は記録なし） | 11/19 | plan、14:16 |
| D-26 | 1回の外出で目的地を複数にするか | 授業：1件。ODPT：複数（入力はすでにリスト） | 授業は採用（理由の記録なし）。ODPT は**未決** | 11/13 の骨組み／記録なし | 11/13 | build-brief（旧1〜2節） |
| D-27 | 影響を受ける住民の数を測る・推定するか | 授業：しない。件数は判定の数で人数ではない（需要のデータがない、本物の個人データを置かない）。ODPT：人口のモデルで推定するか | 授業は採用（当時の理由の記録なし）。ODPT は**未決** | 11/13 の骨組み／記録なし | 11/13 | build-brief（旧2節） |
| D-28 | 来訪者（N16）に応えるか | 未定 | **未決** | Claude Code／— | 11/19 | build brief、11/19 |
| D-29 | 最適な時刻表を自動で探すか | 一般的な最適時刻表の探索はしない。与えた変更の比較に、D-54 に記す範囲を限った候補の順位づけを加える | 当初の授業版の除外は採用（理由の記録なし）。D-54（未決）の範囲だけ拡張。ODPT は D-32 で見直し | 11/13 の骨組み／記録なし。新たな指示は D-54 に記録 | 11/13、拡張は12/2 | build-brief（旧2節）、下の D-54 |
| D-30 | 予約する、または予約できると言うか | しない。オンデマンドの対象であることは予約ではない | 採用 | 11/13 の骨組み／プロジェクトの決まり | 11/13 | build-brief（旧2節）、CLAUDE.md |
| D-31 | ODPT で担当者が住民の報告を見るか | 見る。ただし同梱の架空の報告だけ。公開版の知らせる操作は、何も送らず保存しないデモ（R11c） | **未決** | Taka／— | 11/20 | プロンプトのログ 16:34〜16:38 |
| D-32 | ODPT で、成り立たない外出を最も多く直す時刻表の変更を探すか | 探す。架空の報告の上で、まず既存の便のずらし（R17） | **未決** | Taka／— | 11/20 | プロンプトのログ 16:18、16:38 |
| D-33 | ODPT を作る順番 | 段階1：公開版、日本語の画面、知らせるデモ、担当者のまとまりの表示 → 段階2：変更の探索 → 段階3：12/4 にデータがあればオンデマンド（R12） | **未決** | Claude Code／— | 11/20 | プロンプトのログ 16:38 |
| D-34 | 年齢と目的を聞くか | 任意の粗い年代。目的は決まった一覧から。ODPT だけ。何も保存しない | **未決** | Taka（年代は Claude Code）／— | 11/20 | プロンプトのログ 16:34 |
| D-35 | 改訂した build brief、1つの問いに1つの置き場の構成、CLAUDE.md の決まりを採るか | 採る。変更案がこのファイルに置き換わり、状態は README へ、plan.md は日程・担当・時間だけ | 採用 | Taka（下書きは Claude Code）／Taka と Alex | 11/20 | 下の経緯、2026-11-20 |
| D-36 | N18 は誰のニーズか | 町の交通担当者のもの：計画の見直しの間にも、住民がどの外出をできずにいるかを知りたい。住民は知らせる側 | 採用 | Taka／Taka と Alex | 11/20 | 下の経緯、2026-11-20 17:18 |
| D-37 | 12/3 までに何を、どの順で作るか | Tier 1〜3 をすべて（4節）、作る順番として。住民の AI は Tier 1。担当者の AI：比較の説明（Tier 2）、基準への質問（Tier 3） | 採用 | Alex／Taka と Alex | 11/20 | 下の経緯、2026-11-20 17:35 |
| D-38 | R3a の最初の乗り換えのケースはどれか | 遠丸団地 → 安中駅（乗り換え）→ 碓氷病院前、平日、9時の通院。時刻は手で確かめる。乗り換えの最低時間 ＝ 2つの乗り場の間の徒歩 ＋ ゆとり2分（OpenTripPlanner の既定値）。着く時刻 ＋ 最低時間 ≦ 出る時刻 なら乗り継げる。結果に待ち時間、乗り遅れたときの次の便、遅れのデータが公開されていないことを示す。歩く速さは D-39 | 採用（歩く速さは D-39） | Claude Code／Taka と Alex | 11/20 | r3、2026-11-20 17:47、17:55、18:04 |
| D-39 | D-38 の乗り場の間の徒歩の速さ | 分速80m（秒速1.33m）。出典は不動産の表示に関する公正競争規約施行規則 第9条(9)。OpenTripPlanner v2.4 の既定値と同じ。高齢者向けの選択肢として秒速1.0m（分速60m）（Seino ほか, PLoS ONE 2014：80歳以上の平均 0.92〜1.16 m/s）。乗り場の間の距離はデータの座標による直線距離で、回り道の係数はかけない（出典がない）ため、徒歩が短めに出ることがある | 採用 | Claude Code／Taka と Alex | 11/24 | r3、2026-11-24 11:55 |
| D-40 | 乗り換えがあるとき、R3a はどの便を選ぶか | 終点にいちばん早く着く便。同じ時刻に着く便がいくつかあれば、いちばん遅く出る便（乗り換えの待ちを含めて、途中の時間がいちばん短い）。それでも同じなら、最後のバスに乗るのがいちばん遅い便（乗り換えの停留所を2回通るループの便で、ぐるっと回らない。11/24 13:38 に追加、Taka）。直通の便のエンジンと同じ規則。他の候補は、乗り継ぎを逃したときの次の便（D-38）にだけ使う | 採用（単位の担当者、r3） | Claude Code／Taka | 11/24 | r3、2026-11-24 12:51、13:38 |
| D-41 | 予約の時刻（R2）をいつ作るか | Tier 2 から Tier 1 へ移し、11/24 に R3a と一緒に作る。手で確かめた遠丸団地のケース（9時の予約）を R3a のテストに使うため。D-37 の Tier の表を変える | 採用 | Claude Code／Taka と Alex | 11/24 | 下の経緯、2026-11-24 12:55 |
| D-42 | R3a と予約の入力と出力 | 行き先の欄 `appointment`（"HH:MM"、なくてもよい）。`max_transfers` は 0 か 1。同じ名前の停留所ならどこでも乗り換えられる。理由コード `arrives_after_appointment`。出力に `legs`、`transfers`、`backup` と遅れのデータがない旨を足し、今の欄は残す | 採用（単位の担当者、r3） | Claude Code／Taka | 11/24 | r3、2026-11-24 13:26 |
| D-43 | R3c は運賃と予算をどう出すか | 1回乗るごとの運賃をフィードの `fare_attributes` と `fare_rules` から出す（あんバス：300円、乗り継ぎ割引なし）。前提は「大人・現金」と書く。運賃の載っていない路線があれば不明とし、0円にしない。障害者の半額は注記だけ。入力 `budget_yen`（なくてもよい）。いちばん安い公表された払い方（現金か、使うバスすべてに使える1日券）と比べる（11/24 14:03 に追加、Taka）。理由コード `over_budget` と `fare_unknown`。市のページを出典にした小さなデータファイルで1日券500円を持ち、安くなるときは結果に出す。調べたことを N3 に足す | 採用 | Claude Code／Taka と Alex | 11/24 | 下の経緯、2026-11-24 13:49。r3、2026-11-24 14:03 |
| D-44 | R6：時刻表の変更をどう書き、外出をどう分け、どの2つを固めるか | JSON のシナリオ（`remove_trip`、`shift_trip`、`add_copy`）を読み込んだ時刻表に当てる。変更なしの結果と比べて改善・悪化・不変・未解決（両方成り立つなら家に早く着くほう、次に家を遅く出るほうがよい）。固めたもの：s1 は 11:35 の KS をなくす（hc-001 と tc-001 が悪化）、s2 は平日だけの 18:05 の KS を土曜も走らせる（hc-002 が改善） | 採用（Alex は11/26承認、Taka の既存の合意） | Claude Code／Alex、Taka | 11/24 | units/r6-scenario-comparison.md、2026-11-24 14:09；Alex の返答 2026-11-26 13:39:01.651 |
| D-45 | 結果を説明する AI（R8）は何を使い、費用はどうし、データから外れないようにどうするか | MIT の Parley API（Anthropic 形式）、Claude Opus 5.5（effort low）、MIT の無料の月額 API クレジットの範囲。`anthropic` は追加分として入れる。キーは各自がコミットしない `.env` に置く。AI に渡すのは外出と結果だけ。答えの時刻・金額・分数・停留所名をコードでそれ（か本人の質問）と照らし合わせ、だめなら決まった文（R8b）を出す | 採用（Alex は11/26承認、Taka の既存の合意） | Claude Code／Alex、Taka | 11/24 | units/r8-explanation.md、2026-11-24 15:22；Alex の返答 2026-11-26 13:39:01.651 |
| D-46 | 担当者向けの AI は、シナリオ比較（P1、Tier 2）をどう説明するか | R8 と同じ説明の層と確認。データは比較だけ。外出の件数と ID もコードで確かめる。だめならコードが書く要約。`scripts/compare_scenario.py` に `--explain`。既定は日本語 | 採用（Alex は11/26承認、Taka の既存の合意） | Claude Code／Alex、Taka | 11/25 | units/r8-explanation.md、2026-11-25 11:02；Alex の返答 2026-11-26 13:39:01.651 |
| D-47 | R8 を [P] 問でどう評価するか | 答えはすべて人が採点する（correct／invented／missing／wrong）。表示したものに加えて AI 自身の答えも残し、捨てた答えも数える。AI には期待値やメモを見せない（`input_only`）。問いは `evals/r8-prompts.json`。20問は Claude Code の下書き（p01〜p10 が Tier 2）で、Taka が見直す | 採用（Alex は11/26承認、Taka は11/27承認。20問は下書きのまま） | Claude Code／Alex、Taka | 11/25、11/27 | units/r8-explanation.md、2026-11-25 11:08 と 11:28、2026-11-27 14:55；Alex の返答 2026-11-26 13:39:01.651 |
| D-48 | R9 の架空の判定はどこから来て、どうまとめ、[k] はいくつか | `scripts/make_fictional_checks.py` が決まった seed と書いた手順で 120件を作る（`fictional/checks.json`）。地域・時間帯・用事、またはその組み合わせでまとめる。k = 5。隠したまとまりは数だけ出す | 採用（Alex は11/26承認、Taka の既存の合意） | Claude Code／Alex、Taka | 11/25 | units/r9-grouped-checks.md、2026-11-25 11:10；Alex の返答 2026-11-26 13:39:01.651 |
| D-49 | 担当者が基準について聞くとき、AI に何を渡すか（P2、Tier 3） | 保存した版つきの基準（結果ごとの数と、外出と結果）。求めれば R9 のまとめ。P1 の確認を基準の ID と数で使う。だめならコードが書く要約。`scripts/ask_planner.py` | 採用（Alex は11/26承認、Taka の既存の合意） | Claude Code／Alex、Taka | 11/25 | units/r8-explanation.md、2026-11-25 11:12；Alex の返答 2026-11-26 13:39:01.651 |
| D-50 | 合意済みエンジンを画面と根拠の出力へどうつなぐか | 実装：保存した基準と固定入力でシナリオをPOST比較。古い基準は拒否。JSON出力にフィード・基準・シナリオの識別を含める。AIは明示POST、失敗時は定型文、生のエラーは表示しない。R9は別の架空データとk=5 | 採用（Takaは11/27承認、Alexは11/27 17:47:43.963ボストン承認） | Codex／Taka、Alex | 11/26、11/27 | units/midpoint-workspaces.md、2026-11-27 17:47:43.963 |
| D-51 | 今の状態をどこに置き、README は誰のためのものか | 今の状態を README.md から plan.md の「今の状態」の節へ移す（開発者向けのメモも）。README.md は教授など外の読み手向けに書き直し、名前・担当・内部の経緯・内部資料へのリンクを書かない | 採用（Taka は11/27承認。Alex も承認済みと Taka が伝えた） | Taka（下書きは Claude Code）／Taka、Alex | 11/27 | 下の経緯、2026-11-27 22:26；plan.md「今の状態」 |
| D-52 | 同じ外出条件で翌日をどう確認するか | 結果の「Check next day — YYYY-MM-DD」ボタンで対象日を明示し、選択した外出日の翌日を新たに計算することを本人が確認。他の入力は固定。自然言語による自動再計算・AI操作ツール・自動保存は加えない | 未決（Alexはボタンを明示的に選択。Takaの確認は未記録） | Alex／Alex、11/29 13:46:21.338ボストン；Takaは未記録 | 11/29 | units/midpoint-workspaces.md、2026-11-29 13:46:21.338 |
| D-53 | テスターの意見を画面へどう反映するか | 平易な要約と操作名、開いて読む技術的根拠、参照・集約データを区別した1つの Analytics 画面、少数の非表示と AI の定型文への切り替えの説明、読みやすい JSON 出力 | 未決（Alex の明示的な依頼により実装。Taka の確認は未記録） | Alex／Alex、12/2 04:06:16.673 ボストン、04:15:04.318 にすべての提案を含めると確認。Taka は未記録 | 12/2 | [画面の単位](units/midpoint-workspaces.md)、下の経緯 |
| D-54 | 新しいデータと AI の推奨を求める依頼は、授業版の範囲をどこまで広げるか | 上限内の1便の変更とコードによる候補の順位づけ（2.7）。任意の AI は最上位の比較だけを説明。出典つき OSM 街路地図と、年を明示した別枠の市の人口・通勤通学。R17 全体の最適探索や運行の実現可能性は主張しない | 未決（Alex の明示的な範囲指定により実装。Taka の確認は未記録。D-32 は未決のまま） | Alex／Alex、12/2 04:15:04.318 ボストン。Taka は未記録 | 12/2 | [画面の単位](units/midpoint-workspaces.md)、下の経緯 |
| D-55 | 授業用という表示を繰り返さず、製品としてどう表現するか | 「Reference outings」「sample checks」を使い、全ページのデモのフッターをなくす。生成した統計のそばに小さく「Sample data」と表示。根拠と出典の由来を残し、AI も由来には正直に答える。表示だけの変更でデータ・エンジン・権限は維持 | 未決（Alex が表現の変更を明示的に指示。Taka の確認は未記録） | Alex／Alex、12/2 07:43:25.086 ボストン。Taka は未記録 | 12/2 | [画面の単位](units/midpoint-workspaces.md)、下の経緯 |
| D-56 | 街路地図と路線・停留所図を一緒にするか | D-54 を具体化し、Leaflet 1.9.4 で GTFS 路線と中立の停留所を OSM 街路に重ね、1つの地図で移動・拡大。素材とライセンスはローカル配信、出典を表示、タイルはオンライン。読込失敗時は線と点、JavaScript なしでは SVG を残す。選択した便・結果・個人のデータは地図に載せない | 未決（Alex が統合した表示を明示的に指定。Taka の確認は未記録） | Alex／Alex、12/2 08:12:36.265 ボストン。Taka は未記録 | 12/2 | [画面の単位](units/midpoint-workspaces.md)、下の経緯 |
| D-57 | 2回目の報告で画面をどう改善するか | 囲まれたショートカット行とシナリオの目的カードを外し、実行操作は残す。操作ボタンは緑、市の背景は最下部、集計の意味を保って説明を短縮。両画面で対応するローマ字を日本語名に一貫して併記。データ・出力・エンジン・権限は維持 | 未決（Alex が報告の変更と説明の短縮を明示的に指示。Taka の確認は未記録） | Alex／Alex、12/2 11:19:42.731 ボストン、説明短縮の確認は11:23:36.994。Taka は未記録 | 12/2 | [画面の単位](units/midpoint-workspaces.md)、下の経緯 |
| D-58 | 住民の目的と判定を担当者へどう渡すか | 任意の固定目的一覧、個人保存と別の粗い明示報告、重複防止とフィード識別。共有集計を既定としサンプルは別、画面・出力・AIはk=5。固定比較とODPT公開版の保存しない案は別 | 未決（Alexが実装を明示的に指示。Takaの確認は未記録） | Alex／Alex、12/2 12:16:28.133 ボストン。Takaは未記録 | 12/2 | [R9の単位](units/r9-grouped-checks.md#経緯)、[画面の単位](units/midpoint-workspaces.md#経緯) |

*（D-11 と D-12 は使っていない）*

## 経緯

新しい順。過去の項目は書き換えない。

### 2026-12-02 12:16:28.133（Boston）— 住民の目的と明示的なローカル報告（D-58）

Alex が目的の選択と、担当者の集計につながる入力を求めた。ローカル授業版では、別の出所・k=5を持つ粗い明示報告を認める。
個人保存は公開せず、ODPT公開版の報告案も確定しない。R2、R9a、R16と2.7節へ反映。Takaの確認は未記録。
検討と契約の詳細は [R9の経緯](units/r9-grouped-checks.md#経緯)に記載。

### 2026-12-02 11:19:42.731（Boston）— 印のある2回目の画面改善を反映する（D-57）

- **依頼：** Alex は「3人のテスターがもう一度試しました。これらの変更をしてください」と述べた。添付の2回目の報告は画像と修正の
  要望であり、課題ごとの完了、時間、検証の記録ではない。新たな合格は推定しない。
- **指示された範囲：** 囲まれた導入部のショートカットとシナリオの目的カードを外し、実際の移動・実行機能は残す。操作ボタンを
  緑に統一、市の背景を最下部へ移し、対応する日本語・ローマ字の表示を住民と担当者の各表示へ広げる。元のデータと出力は保持する。
  印のない集計の説明画像については、11:23:36.994 ボストンに Alex が「説明文も短くする」を選んだ。サンプルの判定件数と非表示の意味は残し、
  長い説明を開ける詳細へ移す。
- **記録：** D-57 に Alex の明示的な実装指示を記す。Taka の確認は未記録なので未決に残すが、実装を新たな承認待ちにはしない。
  [画面の詳細](units/midpoint-workspaces.md)に指定された変更を書き、今の検証状況は plan.md に置く。以前の意見と決定は保持する。

### 2026-12-02 08:12:36.265（Boston）— 街路地図と路線・停留所図を重ねる（D-56）

- **明確化：** Alex は別々の図のスクリーンショットとともに、「言いたかったのは、この路線・停留所図に地図を重ね、2つの図を一緒に
  すること」と述べた。この依頼で統合した地図は明示的に指示されている。Taka の確認は未記録なので D-56 は未決に残すが、実装を
  新たな承認待ちにはしない。
- **設計：** D-54 の地理的背景を具体化し、ローカル配信の Leaflet 1.9.4 で、GTFS 路線と中立の停留所を OSM タイルに重ねる。
  EPSG:3857 の1つの表示で各層を一緒に移動・拡大し、出典とライブラリのライセンスを残す。タイルは通常の閲覧時にネット経由で
  取得し、オフライン用の先読みはしない。タイル失敗時も線と点を残し、JavaScript なしでは座標に基づく SVG を使う。
- **境界：** 選択した旅程、成立・不成立の印、個人の外出は重ねず、徒歩計算やエンジンも変えない。D-53・D-54・D-55 の過去の
  経緯は保持する。[画面の詳細](units/midpoint-workspaces.md)と録画の案内は統合表示に合わせ、検証状況は plan.md に置く。

### 2026-12-02 07:43:25.086（Boston）— 製品の中立的な表現とデータの由来を両立する（D-55）

- **指示：** Alex は、授業・デモ・架空という表示を繰り返さない製品らしい画面を求めた。授業の実演であることを認め、3人の
  テスターに再び試してもらう意向も示した。この表示変更は指示されている。Taka の確認は未記録なので台帳は未決に残す。
- **設計：** 画面と AI の説明に reference outings と sample checks を使い、生成した統計のそばに小さく Sample data と表示する。
  共通のデモのフッターをなくす。出典の詳細と根拠の出力は正確に保ち、生成した由来を聞かれたら事実どおり答える。
  データ・計算・権限は変えない。
- **記録：** [画面の設計と詳しい経緯](units/midpoint-workspaces.md)、2.7、R20 の授業版の表示と D-55。過去の根拠は保存する。
  再テストの予定は実施結果ではない。今の検証状況は plan.md に置く。

### 2026-12-02 04:15:04.318（Boston）— 範囲を明示してすべての提案を含める（D-54）

- **指示：** 04:06:16.673 の依頼に続き、Alex は「Include all suggestions now, including new data and AI recommendations
  （新しいデータと AI の推奨を含め、すべての提案を今含める）」を選んだ。実装はこの明示的な指示に従う。Taka の確認は未記録なので台帳は
  未決のまま。これは指示の記録であり、ふたりの合意やテスト結果の記録ではない。
- **設計：** 上限内の1便の除去・ずらし・複製を加える。外出入力を固定し、用意した2つのシナリオと限定した1便のずらしを比べる。
  コードが計算した効果で順位づけし、任意の AI は最上位の比較だけを説明する。出典つきのオンライン街路地図と、区別して表示する公式の
  2020年の市全域の国勢調査の事実を加える。
- **境界：** D-29 の拡張は2.7の限定した候補だけ。R17 全体の探索は未決の D-32 のもとで ODPT の候補に残す。比較から実在の住民への
  効果や運行の実現可能性は主張しない。
- **記録：** [画面の設計と詳しい経緯](units/midpoint-workspaces.md)。2.7、3節と D-29・D-54 を両言語で更新し、過去の経緯は残す。
  今の状態は plan.md に置いたままにする。

### 2026-12-02 04:06:16.673（Boston）— テスターの意見をもとに画面をわかりやすくする（D-53）

- **指示：** 3人のテスターの意見を確認した後、Alex が変更を明示的に依頼し、04:15:04.318 にすべての提案を含めるとした。実装は
  指示されているが、Taka の確認は未記録。
- **設計：** 技術的な根拠より先に平易な要約を置く。操作名、少数のまとまりを隠す扱い、AI の代わりの定型文を説明する。データを
  区別したまま担当者向けの表示を Analytics に集め、JSON を整形する。課題を完了したという報告だけで旧画面が直感的だったとはいえず、
  この改修自体も新たな使いやすさのテスト結果を示すものではない。
- **記録：** [画面の設計と詳しい経緯](units/midpoint-workspaces.md)、2.7 と D-53。もう一方の確認が未記録なので台帳は未決に残し、
  今の状態は plan.md に置く。

### 2026-11-27 22:26 — 今の状態を plan.md へ、README は外の読み手向けに（D-51）

- **問い：** README の大半（ミリ秒の時刻、誰が何を確かめたか、内部の記号、内部資料へのリンク）は教授が読むのに合わないと Taka が
  指摘し、状態は plan.md に置く方がよいのではと尋ねた。
- **考えたこと：** README に短い表で残す、新しい `docs/status.md`、plan.md の節。plan.md には日程・担当・残りの作業がすでにあるので、
  新しいファイルは要らない。
- **決めたこと：** 状態と開発者向けのメモを、内容を変えずに plan.md の「今の状態」へ移す。README は外の読み手向けに書き直す。
  Taka が承認し、Alex も承認済みと伝えた。
- **本文の変更：** 0節と4節を plan.md に向けた。台帳に D-51。CLAUDE.md の決まり。plan.md・単位の文書・final-video.md の本文の参照先。
  README に触れている過去の経緯は書き換えない。

### 2026-11-24 13:49 — 運賃と予算（R3c）の作り方、N3 の根拠（D-43）

- **問い：** R3c で運賃をどう出すか。安中市の高齢の住民にバスのパスは配られているか。
- **考えたこと：** フィード（`fare_attributes`：300円、`transfers=0`。`fare_rules`：4路線すべて）と、11/24 に読んだ市のページ：大人300円、
  小学生150円、未就学児無料、障害者手帳などで半額。1日券500円、1か月5,000円、3か月10,000円。65歳以上の敬老割引回数券は2025年12月29日で
  販売終了。タクシー券（安中地域75歳以上、松井田地域70歳以上）は一般タクシーだけ。免許の自主返納の支援（65歳以上）は証明書の手数料と
  500円×12枚のタクシー券を1回。見つからなかったもの：運転経歴証明書でバスが割引になるか（不明のままにする）。
- **決めたこと：** D-43（Taka と Alex。Taka が伝えた）。N3 の根拠の列に安中市の調べた結果を足す。
- **本文の変更：** 1節 N3 の根拠、5節 D-43。

### 2026-11-24 12:55 — 予約の時刻を Tier 1 へ（D-41）

- **問い：** エンジンには予約の時刻がない。着いた 8:33 に用事を始め 10:03 に終わるため、手で確かめた遠丸団地のケース
  （9:00〜10:30、12:13 帰宅）をそのままテストにできない。
- **考えたこと：** (a) 今 R3a と一緒に予約の時刻を作る（行きは予約までに着く便、用事は着いた時刻と予約の遅いほうから始める）。
  (b) Tier 2 まで待ち、「着いたらすぐ始める」版を手で確かめ直す。
- **決めたこと：** (a)。Taka と Alex が合意（Taka が伝えた）。
- **本文の変更：** 4節の Tier の表で「R2 の予約の時刻」を Tier 2 から Tier 1 へ。5節に D-41。

### 2026-11-20 17:50 — git の動画、Alex の承認、未見のケース（Taka と Alex）

- **会議で決めたこと：** (1) 中間の動画とスライドは git に残し、12/3 の動画は当面コミットしない（D-18）。(2) Alex は D-08（授業版は
  徒歩の上限なし）と D-36（N18 は担当者のニーズ）に同意。(3) 未見の5件は Alex が Claude か Codex と別に用意する。hc-003〜005 の
  人の確認は 11/27 の定例で、どちらかが行う（D-21）。D-38 の乗り換えの最低時間はまだ未決。
- **本文の変更：** 台帳の D-08、D-18、D-21、D-36。

### 2026-11-20 17:42 — 授業版は徒歩の上限なしで確定（Taka）

- **問い：** D-08（11/18）は授業版で徒歩の上限を設けないとしたが、R2 と 11/19 の 12/3 の目標には徒歩の上限と確かめた徒歩の接続が
  残っていた。
- **決めたこと：** D-08 を確定する。住民が両端の徒歩の分数を選び、別の上限は設けない。上限と確かめた徒歩の接続は、ODPT で徒歩を
  計算するときに入れる（R3b の C）。N4 は OR4 で満たす。（Taka が確定。Alex の承認は記録なし）
- **本文の変更：** R2 の授業の欄、引き継いだことの注記、台帳の D-08。コードは変えない。

### 2026-11-20 17:35 — 12/3 までに Tier 1〜3 を、作る順番として（Taka と Alex）

- **問い：** 11/20 のアジェンダは 12/3 の線引き（Tier 1 は必須、Tier 2 は時間があれば、Tier 3 は限界として示す）を提案した。
  12/3 までに何を作るか。
- **考えたこと：** その線引きに住民の AI を Tier 1 へ上げたもの。作業時間（全段階で粗く34〜52時間。Taka は過大と判断）。
  ふたりとも Claude Code と一緒に会議の外で作業すること。
- **決めたこと：** 12/3 までに Tier 1〜3 をすべて、順に作る（D-37。提案は Alex、Taka が同意）。D-16 は置き換え。担当者の AI：
  P1 比較の説明（Tier 2）、P2 基準への質問（Tier 3）。
- **本文の変更：** 4節に作る順番の表を足した。D-16 を置き換えにした。台帳に D-37。

### 2026-11-20 17:18 — N18 は担当者のニーズ（Taka）

- **問い：** N18 は「住民が町に伝えたい」と書いていた。担当者が知りたいほうが大きいのではないか。安中市は実際にどうしているか。
- **考えたこと：** 安中市地域公共交通計画（2026/2/26 策定）、2023年11月の市民意向調査、2024年5月のワークショップ、計画の
  パブリックコメント。市は「行けない場所」を住民に聞いているが、計画ごとに1回だけ。ワークショップは85人、パブリックコメントは
  0件で、計画の指標は成り立たない外出を数えない。2026年3月に路線を再編し、あんなカーを市内全域で始めた。
- **決めたこと：** N18 を担当者のニーズにする（D-36、Taka が承認。Alex の承認は記録なし）。住民が伝えたいことは use case に
  残すが、住民がアプリを使う根拠はない。
- **本文の変更：** 1節の文脈に安中市の計画と2026年3月の再編を足した。N18 を書き直した（ステークホルダー、use case、ニーズ、
  今の充足、根拠、重み 3／5）。OR11 の理由と S4 の利用者を直した。台帳に D-36。

### 2026-11-20 17:08 — 改訂した build brief を採用（Taka と Alex）

- **問い：** 変更案（`docs/build-brief-proposal.md`、コミット 90b02bd、4a8f358、5a3a1ad）を build brief として採り、1つの問いに
  1つの置き場と、CLAUDE.md の新しい決まりにするか。
- **考えたこと：** R1〜R9 の古い build brief のまま。SDM のコア科目の要件の定義（EM.411 Recitation 13）と照らした変更案。
- **決めたこと：** 採る（Taka と Alex が合意。D-35）。*（下書き）* の値と、台帳で未決の行は未決のまま。
- **本文の変更：** 上の本文をすべて変更案の0〜5節に置き換えた。単位ごとの状態の列は README.md に移した。古い本文は git の履歴
  （コミット 5a3a1ad 以前）にある。下の項目は変えていない。

### 2026-11-19 13:33 — 授業版はログインを残す（ふたりで決定）

- **問い：** 11/13 の「授業版にログインは要るか」は、11/19 の Alex のコミットで、Taka の合意なしに「アカウントは最終の作業」に
  置き換わっていた。ふたりとも同意か
- **考えたこと：** 残す（もう作ってテストもある。役割はサーバーで確かめ、パスワードはハッシュで保存するので、11/18 の
  「見た目だけのログイン」という心配は当たらない。プロポーサルで約束している）か、12/3 では外して ODPT 版に近づけるか
- **決めたこと：** 授業版にログインと役割を残す（Taka が 13:33 に同意。Alex は 11/19 に決めていた）。ODPT 版は plan.md の
  とおりログインなしの公開版。アカウントの詳しい設計は、上の問い2のまま
- **本文の変更：** なし

### 2026-11-19 03:57:50.209 — 中間の両画面を指示によりローカル実装

Alex が録画前に元の提案の中間の流れを作るよう指示しました。本文では直通の中間と12/3 の全体目標を区別し、
詳細な判断と証拠を[画面の単位](units/midpoint-workspaces.md)に記録しました。以前の範囲の経緯は維持します。

### 2026-11-19 — 提案の授業版の全範囲を12/3 に向けて確認（Alex が決定）

- **問い：** 以前の未決の範囲の問いは、まだ提案の約束を省く選択肢を残すのか。
- **考えたこと：** 5つの元文書、授業と ODPT の違い、ケース数の食い違い、R9。
- **決めたこと：** Alex の指示どおり、12/3 までに提案の授業最終の全範囲を実現する目標で進める。R1〜R9 の番号は維持し、
  横断的な確認項目を明記する。広い方の出典を満たすため、作業上のケース数は20〜30件とする。完成済みと主張するものではなく、
  どちらの共同作業者についても追加の空き時間を仮定しない。
- **本文の変更：** R2・R3・R5〜R8 を具体化。全範囲の節と不足していた単位を追加。範囲を縮めるかの問いを実装・配分の問いに
  置き換えた。以前の経緯は変更していない。

### 2026-11-18 17:36 — R9：担当者が、架空の住民の申し込みのまとめを見る（決定、12/3 向け）

- **問い：** 授業の最終で、担当者は、実在のデータを使わずに、住民が入れたものも見られるようにするか
- **考えたこと：** 提案では授業版の任意の機能（Solution Flow の13〜15）で、担当者はそれに頼ってはいけないとしている。今日の早い時間には、
  中間の後の選択肢として書いただけだった（plan.md の経緯、17:14）
- **決めたこと（Alex、11/18 の定例）：** 12/3 に向けて入れる。架空の申し込みだけ。残す前に粗くまとめる。少人数のまとまりは出さないか合わせる。
  数は判定の回数と書き、住民の数や需要とは書かない。テスト用の外出の結果とは分ける。住民一人ひとりの外出は担当者に見せない。
  「実在の個人データの保存」と「実際の需要の測定」は「やらないこと」に残す
- **未決：** 誰がいつ作るか。時間の問い（plan.md の経緯、16:50）に加わる
- **本文の変更：** 1に R9 を追加。5に単位を追加

### 2026-11-18 16:36 — 1.125 の提案の文書と、今作っているものの比較（未決）

- **問い：** Alex は、授業の Drive フォルダにある5つの文書（proposal.pdf、proposal.pptx、Life_Without_Driving_Flows.pptx、
  P2 - Solution Flow.docx、P2 - Solution Flow Q&A.docx。どれも 10/29）をもとに 1.125 の提出物を作っている。今作っているものと
  食い違わないか
- **分かったこと（一致）：** 外出の定義（出発地 → 目的地1つ → そこでの時間 → 帰り）。計算はコード、説明は AI。結果は4種類。
  欠けたデータを「便なし」にしない。出どころ・取得日・有効期間を残す。Python と SQLite。テスト用の外出は自分たちで決め、
  手で確かめた答えを持ち、一部を見ないで残す。11/18 に下書きした `outings/` のファイルは、文書の「各ケースに日付・出発地・
  目的地・滞在時間・期限・手で確かめた結果と出典」と合う
- **分かったこと（差）：**

  | # | 文書（Alex の提案） | この方針・plan.md・コード | 重さ |
  |---|---|---|---|
  | 1 | 中間（~11/19）：動くエンジンと、住民・担当者の2つの画面、役割のチェック、基準の地図。Solution Flow は「中間で、フォーム → 計算 → 担当者の流れを通しで見せる」 | 中間はコマンドの出力だけ。画面・役割・地図はない | 大。動画で提案からの変更を説明する必要がある。ワイヤーフレームが助けになる |
  | 2 | アカウントと役割のチェックは授業版の中核。合格の条件に「UI・API・AI ツールから他人のデータに触れない」 | 下の6の1（ログイン）が未決 | 大。提案ではもう約束している |
  | 3 | AI の説明と20問での評価は授業版の中核 | R8 は未定、または余裕があれば | 大 |
  | 4 | 乗り換えは片道1回まで、徒歩も含める（授業版の範囲） | 直通の便だけ、徒歩なし | 中。提案に従えば、授業の最終までに乗り換えと徒歩が要る |
  | 5 | 運賃と予算の上限を入力と結果に含む | R2 に費用はない。エンジンは運賃を扱わない | 中 |
  | 6 | 手で確かめるケースの数：proposal.pdf は 20–30件、proposal.pptx は 10–15件 | 下の6の3：5件から 20–30件へ | 中。提案の2つのファイルの間でも違う。pptx のほうが後で直されている（10/29 14:11、pdf は 10:44） |
  | 7 | FastAPI、pandas、RAG + LLM、地図（Leaflet か Google Maps） | Python の標準機能と SQLite だけ。stack は要確認 | 小。動画では実際に使っているものだけを言う |
  | 8 | 担当者の地図、まとめての判定、3–5か所の目的地 | 地図はこの方針にない。外出は1区間だけ | 小〜中。最終に向けた範囲の話 |
  | 9 | 出発地がバス停ならそう言う。家から家までには徒歩の確認が要る | 今の外出はバス停から出てバス停に戻る | 小。結果か外出のファイルに「バス停から」と書く |

- **考えたこと：** 今日のコマンド・テスト・外出のファイルはこのまま進めてよい。食い違いはない。小さな足しとして、外出のファイルに
  市の KS 線の時刻表 PDF を出典として入れる
- **決めたこと：** まだなし。Alex と決めること：中間の動画で差をどう説明するか（1）、ログイン（2）と AI の評価（3）。2と3は、
  この方針の要件と6の「一緒に決めること」を変える
- **本文の変更：** まだなし

### 2026-11-26 13:39:01.651 — AlexによるD-44〜D-49の確認

- **問い：** 2つのシナリオ、Parleyの説明と評価、k=5の架空集計に合意するか。
- **決定：** Alexは3問すべてに明示的に合意。D-47はTakaの正式承認を採点結果から推定せず、未決のままにする。
- **本文変更：** 両言語の台帳の承認欄。範囲とエンジンの契約は変えない。D-50は画面接続の確認用の案。
