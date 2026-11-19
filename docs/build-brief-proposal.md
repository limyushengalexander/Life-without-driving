# Build Brief — proposed revision (変更案), for the Nov 20 meeting

> **Proposal, 2026-11-19, prepared by Claude Code at Taka's request. Not agreed.** This file is a proposal kept
> apart from [build-brief.md](build-brief.md), which stays in force until Taka and Alex both agree. Every value
> marked *(draft)* is a suggestion to change. If agreed, this replaces build-brief.md and this file is removed.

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

### The changes

**A. No new files. One place per question.**

| Question | The only place |
|---|---|
| What works now? How do I run it? | README.md |
| What do we build, for whom, and why? Class or ODPT? | build-brief.md (this draft) |
| When, who, how many hours? | plan.md |
| How is each part built? | docs/units/ (design detail and detailed history) |
| What did we ask the AI? | docs/prompt-log.md (unchanged) |

**B. build-brief.md reads top to bottom:** stakeholders and needs (§1) → requirements, class and ODPT (§2) →
result shape and data (§3) → units with tests and status (§4) → decision register (§5). There is no separate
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

---

## §0. Where things go

See the table in Proposal A. This section stays in the final document as the reference for the rule.

## §1. Stakeholders and needs

Evidence comes from public documents only; we have not interviewed residents or officials. "Assumption" means
we have no evidence yet. Weights are 0–5 *(draft)*: the class version is judged by the professor, the ODPT version
by the challenge judges, so the weights differ. A need marked **must** is pass or fail: it is never traded off
against the others, whatever the score.

| ID | Stakeholder | Need | Evidence | Class wt | ODPT wt |
|---|---|---|---|---|---|
| N1 | Resident who no longer drives | Know whether I can go, do the errand and get home the same day | Statistics Bureau: nearly half of older people without a licence find getting around inconvenient, especially to hospital ([r4_case07](https://www.stat.go.jp/dstart/case/pdf/r4/r4_case07.pdf); year of the original survey not confirmed). Daisen City shared-taxi survey, free answers: if the hospital is busy they miss the 11:00 return trip; no bus back until 12:00 ([PDF](https://www.city.daisen.lg.jp/uploads/contents/archive_0000001524_00/03_H30_noriai.pdf)) | 5 | 5 |
| N2 | Resident | Keep a fixed appointment (for example a clinic) | Daisen City free answers above (return depends on when the hospital visit ends) | 4 | 4 |
| N3 | Resident | Know what the outing costs | Cabinet Office R3: replacing a car with taxis costs about ¥0.5–2.29 million a year in depopulated areas (model estimate) ([PDF](https://www8.cao.go.jp/koutu/chou-ken/r03/kourei/pdf/file1.pdf)). Against: in Daisen City only 4.1% asked for lower fares. So cost is an axis, not the main claim | 3 | 3 |
| N4 | Resident | Walk only as far as I can | MLIT 2026 policy on transport gaps lists "housing estates with many slopes within 300 m of a stop" as an example ([PDF](https://www.mlit.go.jp/sogoseisaku/transport/content/002005747.pdf)) | 3 | 4 |
| N5 | Resident, family, helper | Use it without app skills, or with someone helping | Assumption | 2 | 5 |
| N6 | Resident | Know what else could work when the bus does not (another time, on-demand) | Obama City R4: 60% of on-demand users want better operating days and times ([PDF](https://www1.city.obama.fukui.jp/kurashi/kokyokotsu/osirasenado/p006143_d/fil/siryou1.pdf)); otherwise assumption | 2 | 4 |
| N7 | Town transport planner | Know which condition stops outings, without GIS skills | MLIT planning handbook is written for bodies with "one or no dedicated staff" ([page](https://www.mlit.go.jp/sogoseisaku/transport/sosei_transport_tk_000058.html)); Kyushu evaluation guide: some indicators "cannot be calculated without GIS software" ([PDF](https://wwwtb.mlit.go.jp/kyushu/content/R4_hyouka.pdf)) | 5 | 4 |
| N8 | Planner, council | See who a timetable change helps and who it harms | MIC R4 survey: in Gotsu City a cut moved the return trip to 13:00 and was changed to 14:00 after residents asked ([PDF](https://www.soumu.go.jp/main_content/000789182.pdf)) | 5 | 4 |
| N9 | Everyone | Trust the result: source, data date and assumptions shown, nothing invented | Project rule ("code calculates; AI explains") | 5 | 5 |
| N10 | Resident | Keep my outings private | Project rule (no real personal data) | 4 | 3 |
| N11 | Professor (1.125) | A working, polished build; engineering decisions explained; reproducible from the README | The professor's final requirements (plan.md) | 5 | 0 |
| N12 | ODPT judges | Criterion ①: contribution to solving a social problem | [challenge2026.odpt.org](https://challenge2026.odpt.org/) | 1 | 5 |
| N13 | ODPT judges | Criterion ②: impact of using open data | same | 1 | 5 |
| N14 | ODPT judges | Criterion ③: technical completeness | same | 1 | 4 |
| N15 | ODPT judges | Criterion ④: UI/UX completeness | same | 1 | 5 |
| N16 | Visitor (including from abroad) | Reach places without a car | Japan Tourism Agency R7 survey: using transport is among visitors' top problems ([PDF](https://www.mlit.go.jp/kankocho/content/001998584.pdf)) | 0 | 2 |
| N17 | ODPT organiser (challenge office) | The entry conditions: use the target datasets (Public Transportation Open Data Center or GTFS Data Repository); keep the app free and public during the contest period (to Mar 12, 2027); submit through the developer site within the period; follow the API terms | [challenge2026.odpt.org](https://challenge2026.odpt.org/) entry rules | 0 | 5 (**must**) |

## §2. Requirements

Each requirement has a **type**. A **function** says what the system does; functions are the rows of the
morphological matrix. A **quality or constraint** says how well, or under what condition; it does not become a row,
it narrows the options. **R1–R9 are the current requirements. R10–R15 are candidates *(draft)*.** R3 is split into
R3a–R3c because it holds three separate functions. R13 (calculated walking) is withdrawn: it is an option of R3b,
not a requirement.

| # | Type | Requirement | Needs | Class (Dec 3) | ODPT (Jan 11) |
|---|---|---|---|---|---|
| R1 | Function | Import the selected fixed-route services, keeping source, retrieval date and valid service dates | N9, N13, N17 | An-bus GTFS, 4 routes | Same, plus GTFS-Flex if R12 |
| R2 | Function | Take and confirm one outing: start, destination, date, activity window or fixed appointment and duration, return deadline, walking, transfer limit, budget | N1, N2, N3, N4, N5 | Yes, one destination (D-26). Walking limit: **open (D-08 vs Dec 3 target)** | Several destinations: open (D-26) |
| R3a | Function | Find the outward and return journeys around the activity, at most one transfer each way | N1, N2, N12, N14, N11 | Yes | Yes |
| R3b | Function | Account for walking between home or destination and the stops | N4, N1, N13, N11 | Yes | Yes |
| R3c | Function | Work out the fare; unknown fares are never 0 | N3, N11 | Yes | Open |
| R4 | Function | Give one result with its reason: works by the published timetable, no suitable journey, unable to determine | N1, N7, N9, N12, N5 | Yes | Adds `potentially_works_with_on_demand` (R12) |
| R5 | Quality | Results are checked: documented test outings through the same engine, a held-out subset, a stored versioned baseline | N9, N11, N14, N7 | 20–30 hand-checked outings (working target) | Same set, rechecked against the timetable at submission |
| R6 | Function | Apply hypothetical timetable changes to copies of the baseline and show improved, worsened, unchanged, unresolved | N8, N12, N7, N11 | Yes, 2–3 changes | Yes |
| R7 | Quality | Every result shows its assumptions, source/retrieval date and validity dates | N9, N14, N11 | Yes | Yes |
| R8 | Function | Explain the result in plain language and answer limited follow-up questions, with citations or stated uncertainty; the result still appears if the AI fails; 20-prompt evaluation | N1, N5, N9, N11, N15 | Yes | Open |
| R9 | Function | Show the planner grouped checks from fictional resident submissions; small groups withheld; counts labelled as checks | N7, N8, N10 | Yes | Open |
| R10 | Quality | *(candidate)* Easy or assisted use: large text, plain language in the user's language, usable by a helper sitting with the resident | N5, N15, N1 | Optional | Yes |
| R11 | Constraint | *(candidate)* Free and public for everyone, no login, nothing stored, kept running until Mar 12, 2027 | N17, N10, N12, N13, N15 | No | **Required** |
| R12 | Function | *(candidate)* Say whether an outing could work with on-demand service (Anna-car), if Annaka's GTFS-Flex data exists | N6, N13, N17, N12, N1 | No | If the data exists (check Dec 4) |
| R13 | — | *Withdrawn: calculated walking is option C of R3b* | — | — | — |
| R14 | Constraint | *(candidate)* Each resident's outings are seen only by that resident; roles are checked on the server | N10, N11 | Yes | Yes (met by storing nothing, R11) |
| R15 | Function | *(candidate)* Show the planner a map, filters and evidence they can export | N7, N8, N15, N13 | Yes | Yes |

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
| R6 Compare timetable changes | Predefined changes on copies of the baseline | Changes the planner enters | ~~Search for the best timetable~~ (D-29) | A | A or B |
| R6 Report the effect of a change | Change in the number of test outings and checks that work | + Estimated change in residents who could make the trip (needs a population model) | — | A | open (D-27) |
| R8 Explain the result | Fixed sentence from the reason code | Fixed sentence + grounded AI with citations | ~~Free AI answer~~ (R7) | B | A or B (open) |
| R9 Group resident checks | Counts by coarse group | Counts by group on the map | ~~Individual records~~ (R14) | open | open |
| R12 Cover on-demand | None | Say whether on-demand could work | ~~Book a ride~~ (D-30) | A | B if the data exists |
| R15 Show the planner | Table | Map and table | Map, table and evidence export | C | C |

**Qualities and constraints, and how each version meets them:**

| Requirement | What it rules out or forces | Class | ODPT |
|---|---|---|---|
| R5 Results are checked | Every option must be testable against hand-checked outings | 20–30 cases, held-out subset | Recheck at submission |
| R7 Results show sources | Rules out answers that cannot cite their source (R8 option C) | Yes | Yes |
| R10 Easy or assisted use | Forces the helper form (R2-C) and plain, large text | English screens with a romaji switch (D-13) | Japanese screens |
| R11 Free and public | Rules out a local-only demo and accounts | — (local demo) | Public website; no login (D-17); nothing stored |
| R14 Private outings | Rules out showing individual records (R9 option C) | Fictional accounts, checked on the server (D-17) | Met by storing nothing (R11) |

**House of Quality** *(draft)*. ◎ = 9, ○ = 3, △ = 1. Score = sum of weight × strength. Computed, not hand-added.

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
| D-06 | Planner sees residents' search records? | Not now; option for later | open (option) | Taka / — | Nov 18 | plan, 17:14 |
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
| D-29 | Search for the best timetable automatically? | No; the planner compares given changes | accepted (no reason recorded) | Nov 13 skeleton / not recorded | Nov 13 | build-brief (old §2) |
| D-30 | Make bookings, or say a booking is available? | No; on-demand eligibility is not a booking | accepted | Nov 13 skeleton / project rule | Nov 13 | build-brief (old §2), CLAUDE.md |

*(D-11 and D-12 are left unused in this draft for numbering adjustments.)*

---
---

# Build Brief — 変更案（11/20 の会議用）

> **変更案、2026-11-19。Taka の依頼で Claude Code が作成。合意していない。** 今の [build-brief.md](build-brief.md) とは別の
> ファイルで、Taka と Alex が合意するまで今の build-brief.md が有効。*（下書き）* と書いた値は変えるための案。合意したら、これが
> build-brief.md に置き換わり、このファイルは消す。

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

### 変更

**A. 新しいファイルは作らない。1つの問いに置き場は1つ。**

| 問い | 唯一の置き場 |
|---|---|
| 今何が動くか。どう動かすか | README.md |
| 何を、誰のために、なぜ作るか。授業か ODPT か | build-brief.md（この下書き） |
| いつ、誰が、何時間 | plan.md |
| 各部分をどう作るか | docs/units/（設計の詳細と詳しい経緯） |
| AI に何を頼んだか | docs/prompt-log.md（そのまま） |

**B. build-brief.md は上から順に読む：** ステークホルダーとニーズ（1節）→ 要件、授業と ODPT（2節）→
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

---

## 0節 置き場所

提案 A の表のとおり。最終の文書でも、決まりの参照先としてこの節を残す。

## 1節 ステークホルダーとニーズ

根拠は公開資料だけで、住民や担当者には聞き取りをしていない。「仮定」は根拠がまだないもの。重みは 0〜5 *（下書き）*。授業版は先生が、
ODPT 版は審査員が評価するので、重みが違う。**必須**と書いたニーズは満たすか満たさないかで、点に関係なく、ほかのニーズと
引き換えにしない。

| ID | ステークホルダー | ニーズ | 根拠 | 授業の重み | ODPT の重み |
|---|---|---|---|---|---|
| N1 | 運転をやめた住民 | 行って、用事を済ませ、その日のうちに帰れるか知りたい | 統計局：免許を持たない高齢者の5割近くが移動に不便、特に病院（[r4_case07](https://www.stat.go.jp/dstart/case/pdf/r4/r4_case07.pdf)。元調査の年は未確認）。大仙市の乗合タクシー利用者アンケートの自由記述：病院が混むと 11時の帰りの便に間に合わない、帰りのバスが 12時まで無い（[PDF](https://www.city.daisen.lg.jp/uploads/contents/archive_0000001524_00/03_H30_noriai.pdf)） | 5 | 5 |
| N2 | 住民 | 決まった予約の時刻を守る（通院など） | 上の大仙市の自由記述（帰りが通院の終わる時刻に左右される） | 4 | 4 |
| N3 | 住民 | 外出にいくらかかるか知りたい | 内閣府 R3：車の代わりにタクシーだと過疎地で年約50万〜229万円（モデル試算）（[PDF](https://www8.cao.go.jp/koutu/chou-ken/r03/kourei/pdf/file1.pdf)）。逆に、大仙市で「料金を安く」は 4.1%。費用は主張ではなく軸として扱う | 3 | 3 |
| N4 | 住民 | 歩ける範囲だけ歩きたい | 国交省 取組方針2026 が交通空白の例に「バス停から300m圏内だが坂道が多い団地」を挙げる（[PDF](https://www.mlit.go.jp/sogoseisaku/transport/content/002005747.pdf)） | 3 | 4 |
| N5 | 住民・家族・支援者 | アプリに慣れていなくても、または誰かの助けで使える | 仮定 | 2 | 5 |
| N6 | 住民 | バスがだめなとき、ほかに何ならいけるか知りたい（別の時間、オンデマンド） | 小浜市 R4：デマンド利用者の 60% が運行日時の改善を希望（[PDF](https://www1.city.obama.fukui.jp/kurashi/kokyokotsu/osirasenado/p006143_d/fil/siryou1.pdf)）。ほかは仮定 | 2 | 4 |
| N7 | 町の交通担当者 | GIS の技能がなくても、外出を止めている条件を知りたい | 国交省の計画の手引きは「専任の担当者が１名又は不在」の団体向け（[ページ](https://www.mlit.go.jp/sogoseisaku/transport/sosei_transport_tk_000058.html)）。九州運輸局の評価の手引き：一部の指標は「GIS ソフトウェアを用いなければ算出できない」（[PDF](https://wwwtb.mlit.go.jp/kyushu/content/R4_hyouka.pdf)） | 5 | 4 |
| N8 | 担当者・協議会 | 時刻表の変更で誰が助かり、誰が困るかを見たい | 総務省 R4 実態調査：江津市は減便案で帰りが 13時発になり、住民要望で 14時発に修正（[PDF](https://www.soumu.go.jp/main_content/000789182.pdf)） | 5 | 4 |
| N9 | 全員 | 結果を信じられる：出典・データの日付・前提が見え、作り話がない | プロジェクトの決まり（「計算はコード、説明は AI」） | 5 | 5 |
| N10 | 住民 | 自分の外出を他人に見られたくない | プロジェクトの決まり（本物の個人データを置かない） | 4 | 3 |
| N11 | 先生（1.125） | 動いて仕上がっている。設計の判断が説明されている。README から再現できる | 先生の最終の要件（plan.md） | 5 | 0 |
| N12 | ODPT 審査員 | 基準①：社会課題の解決への寄与 | [challenge2026.odpt.org](https://challenge2026.odpt.org/) | 1 | 5 |
| N13 | ODPT 審査員 | 基準②：オープンデータ活用のインパクト | 同上 | 1 | 5 |
| N14 | ODPT 審査員 | 基準③：技術的な完成度 | 同上 | 1 | 4 |
| N15 | ODPT 審査員 | 基準④：UI/UX の完成度 | 同上 | 1 | 5 |
| N16 | 来訪者（海外からを含む） | 車なしで目的地に行ける | 観光庁 R7 受入環境アンケート：交通機関の利用が困りごとの上位（[PDF](https://www.mlit.go.jp/kankocho/content/001998584.pdf)） | 0 | 2 |
| N17 | ODPT の主催者（事務局） | 応募条件：対象のデータセット（公共交通オープンデータセンターか GTFS データリポジトリ）を使う。コンテスト期間中（2027/3/12 まで）無償で公開する。期間中に開発者サイトから提出する。API の規約を守る | [challenge2026.odpt.org](https://challenge2026.odpt.org/) の応募規定 | 0 | 5（**必須**） |

## 2節 要件

要件には**種類**がある。**機能**はシステムがすることで、形態マトリクスの行になる。**品質・制約**はどれだけよく、どんな条件の下でかを
言うもので、行にはならず、選択肢を絞る。**R1〜R9 が今の要件。R10〜R15 は候補 *（下書き）*。** R3 には別々の機能が3つ入っている
ので R3a〜R3c に分けた。R13（計算する徒歩）は取り下げた。要件ではなく、R3b の選択肢の1つだから。

| # | 種類 | 要件 | ニーズ | 授業（12/3） | ODPT（1/11） |
|---|---|---|---|---|---|
| R1 | 機能 | 選んだ路線の時刻表を、出典・取得日・有効期間つきで取り込む | N9、N13、N17 | あんバスの GTFS、4路線 | 同じ。R12 なら GTFS-Flex も |
| R2 | 機能 | 外出1回の条件を受け取り、確認する：出発地、目的地、日付、用事の時間帯または予約と所要時間、帰りの期限、徒歩、乗り換えの上限、予算 | N1、N2、N3、N4、N5 | する。目的地は1件（D-26）。徒歩の上限は**未決（D-08 と 12/3 の目標）** | 目的地を複数にするか未決（D-26） |
| R3a | 機能 | 用事の前後の行きと帰りの経路を探す。乗り換えは片道1回まで | N1、N2、N12、N14、N11 | する | する |
| R3b | 機能 | 家や目的地とバス停の間の徒歩を扱う | N4、N1、N13、N11 | する | する |
| R3c | 機能 | 運賃を出す。わからない運賃を0にしない | N3、N11 | する | 未決 |
| R4 | 機能 | 理由つきの結果を1つ返す：時刻表上は成立／適した便なし／判定できない | N1、N7、N9、N12、N5 | する | `potentially_works_with_on_demand` を足す（R12） |
| R5 | 品質 | 結果が確かめられている：記録したテスト用の外出を同じエンジンで流す、未見の一部、版管理した基準の保存 | N9、N11、N14、N7 | 手で確かめた20〜30件（作業上の目標） | 同じセットを、提出時の時刻表で照らし直す |
| R6 | 機能 | 仮の時刻表変更を基準の写しに当て、改善・悪化・不変・未解決を示す | N8、N12、N7、N11 | する。2〜3通り | する |
| R7 | 品質 | どの結果にも、前提・出典と取得日・有効期間を示す | N9、N14、N11 | する | する |
| R8 | 機能 | 結果を平易な言葉で説明し、限られた追加の質問に答える。出典つきか、不確かさを示す。AI が止まっても結果は出る。20問で評価 | N1、N5、N9、N11、N15 | する | 未決 |
| R9 | 機能 | 担当者に、架空の住民の判定をまとめて見せる。小さい集団は隠す。件数は判定の数と書く | N7、N8、N10 | する | 未決 |
| R10 | 品質 | *（候補）* やさしい・代理の利用：大きな文字、利用者の言語での平易な言葉、本人の横で支援者が使える | N5、N15、N1 | 任意 | する |
| R11 | 制約 | *（候補）* 誰でも無償で使える。ログインなし、何も保存しない、2027/3/12 まで動かす | N17、N10、N12、N13、N15 | しない | **必須** |
| R12 | 機能 | *（候補）* 安中市の GTFS-Flex があれば、オンデマンド（あんなカー）なら成り立つかを示す | N6、N13、N17、N12、N1 | しない | データがあれば（12/4 に確認） |
| R13 | — | *取り下げ：計算する徒歩は R3b の選択肢 C* | — | — | — |
| R14 | 制約 | *（候補）* 住民の外出は本人だけが見られる。役割はサーバーで確かめる | N10、N11 | する | する（R11 で何も保存しないので満たす） |
| R15 | 機能 | *（候補）* 担当者に地図・絞り込み・出力できる根拠を見せる | N7、N8、N15、N13 | する | する |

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
| R6 時刻表の変更を比べる | 基準の写しに決めた変更を当てる | 担当者が入れた変更 | ~~最適な時刻表を探す~~（D-29） | A | A か B |
| R6 変更の効果を示す | 成り立つテスト用の外出と判定の件数の変化 | ＋ 行けるようになる住民の推定の変化（人口のモデルが要る） | — | A | 未決（D-27） |
| R8 結果を説明する | 理由コードからの定型文 | 定型文 ＋ 出典つきの AI | ~~自由な AI の回答~~（R7） | B | A か B（未決） |
| R9 住民の判定をまとめる | 粗い集団ごとの件数 | 地図の上で集団ごとの件数 | ~~1件ずつの記録~~（R14） | 未決 | 未決 |
| R12 オンデマンドを扱う | しない | オンデマンドなら成り立つかを示す | ~~予約する~~（D-30） | A | データがあれば B |
| R15 担当者に見せる | 表 | 地図と表 | 地図・表・根拠の出力 | C | C |

**品質と制約、それぞれの版での満たし方：**

| 要件 | 何を外すか、何を求めるか | 授業 | ODPT |
|---|---|---|---|
| R5 結果が確かめられている | どの選択肢も、手で確かめた外出と照らせること | 20〜30件、未見の一部 | 提出時に照らし直す |
| R7 結果に出典を示す | 出典を示せない回答（R8 の C）を外す | する | する |
| R10 やさしい・代理の利用 | 支援者のフォーム（R2 の C）と、平易で大きな文字を求める | 英語の画面とローマ字の切り替え（D-13） | 日本語の画面 |
| R11 無償で公開 | 手元だけのデモとアカウントを外す | —（手元のデモ） | 公開のウェブサイト。ログインなし（D-17）。何も保存しない |
| R14 外出は本人だけ | 1件ずつの記録を見せること（R9 の C）を外す | 架空のアカウント、サーバーで確かめる（D-17） | 何も保存しないので満たす（R11） |

**House of Quality** *（下書き）*。◎＝9、○＝3、△＝1。点＝重み × 強さの合計。手計算ではなくコードで出した。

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

## 5節 決定の台帳

状態：**未決**、**採用**、**D-xx で置き換え**。「提案／承認」は誰か。*記録なし* は、もう一方の同意が記録にないこと。詳細はリンク先の経緯。

| ID | 問い | 選んだもの | 状態 | 提案／承認 | 日付 | 詳細 |
|---|---|---|---|---|---|---|
| D-01 | バス停は名前で指定するか、ID か | 名前。画面では一覧から選ばせる | 採用 | Claude Code／11/13 の会議（承認者は記録なし） | 11/13 | r3、16:51–16:58 |
| D-02 | 結果の状態と理由コード。最初の理由だけ。欠けた時刻。日曜。どの便を選ぶか | 作ったとおりの最初の版 | **未決**（承認点 2a、2c〜2f） | Claude Code／— | 11/13 | r3、16:59 |
| D-03 | 画面の前に外出1件をどう動かすか | `outings/` のファイルに `check_outing.py` を流す。読める数行は英語。「No direct bus」の言い回し | 採用 | Claude Code／Taka | 11/18 | r3、16:24 |
| D-04 | 手で確かめた外出は誰のものか、なぜその時刻か | 運転をやめた高齢者の買い物。9:00〜13:00 と 15:30〜20:00 | 採用 | Claude Code／Taka | 11/18 | r3、16:55、16:57 |
| D-05 | 中間で何を見せるか | 案 A ＋ 最小の Web ページ | D-15 で置き換え | Claude Code／Taka | 11/18 | plan、17:14 |
| D-06 | 担当者が住民の検索記録を見るか | 今はしない。後の選択肢 | 未決（選択肢） | Taka／— | 11/18 | plan、17:14 |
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
| D-29 | 最適な時刻表を自動で探すか | しない。担当者は与えた変更を比べる | 採用（理由の記録なし） | 11/13 の骨組み／記録なし | 11/13 | build-brief（旧2節） |
| D-30 | 予約する、または予約できると言うか | しない。オンデマンドの対象であることは予約ではない | 採用 | 11/13 の骨組み／プロジェクトの決まり | 11/13 | build-brief（旧2節）、CLAUDE.md |

*（この下書きでは、番号の調整のため D-11 と D-12 は使っていない）*
