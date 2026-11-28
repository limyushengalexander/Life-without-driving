# Plan

When we build what, and who does what. What we build is in [build-brief.md](build-brief.md). This plan changes as
we go. Hours are estimates. English first, Japanese below. If the two differ, fix both.

The overall order is: class midpoint (Nov 19), class final (Dec 3), ODPT submission (Jan 11, 09:59 Boston time).
We do most of the work together in the meetings. Meetings end by 18:00. Dec 11 is off.

## Current status

Moved here from the README on Nov 27 (D-51); the README is now written for outside readers. This section is the
only place for current status (build brief §0). Entries below are as they stood in the README, unchanged.

### The midpoint version (as of Nov 19)

This section records what the midpoint showed. For the current state, see [Status by unit](#status-by-unit-nov-27) below.

- Import the selected An-bus GTFS feed into SQLite, retaining source, retrieval time, SHA256, version and validity.
- Fictional local resident/planner accounts, server-side roles, eight-hour sessions, and resident-owned saved
  fictional outings. The planner does not see residents' private saved outings.
- Resident flow: choose stops and outing conditions → review and confirm → calculate → inspect the result,
  assumptions and source dates → optionally save the result to that resident's account.
- Planner flow: open the stored, versioned baseline of five reference outings, with a map and results table.
  It works without resident submissions. Refresh it deliberately with the preparation command below.
- One destination, direct buses, and separately supplied home-side/destination-side walking minutes. All travel
  times are Japan local time. Walking durations are assumptions, not calculated or independently measured routes.
- Five documented references cover success, failure and unknown. **Two have recorded human checks; three were
  independently checked against source material by Codex and still await human confirmation.** They are development
  references, not held-out cases. See the [reference audit](units/midpoint-reference-checks.md).

At the midpoint, transfers, fares/budgets, AI explanations, timetable-scenario comparison and R9 aggregation were not
implemented. The December 3 target retains those agreed class features. On-demand integration remains a
class stretch goal / ODPT feature; the app never books transport. Only the first failing reason is shown.

### Status by unit (Nov 27)

The units and their
requirements are in the build brief §4.

| Unit | Status | Owner |
|---|---|---|
| Repository, README, AI tool instructions | In progress; README steps reproduced on a fresh clone on macOS by Claude Code (Nov 25: 299 passed, 1 skipped without the AI extra; demo server starts); Windows working-checkout verification by Codex Nov 26: 309 passed, 1 skipped (AI extra absent), audited feed re-imported with fares, isolated HTTP preview checked; Nov 27 pre-push full suite with the AI extra installed: 310 passed in 154.96 seconds (held-out cases excluded); fresh Windows install and reproduction by another person still pending | Alex |
| Timetable import | Done for An-bus (4 routes) | Taka |
| Journey engine | Direct buses, given walking, one transfer (R3a), appointment times, and fares with a budget and the one-day pass (R3c) done (Nov 24). A database imported before Nov 24 has no fares: run `scripts/fetch_gtfs.py --from-disk` | Taka |
| Reference outing set and baseline | 16 cases, all matching the engine: hc-001 to hc-005 and tc-001 to tc-004 checked by a person in every row (hc-003–005 and tc-002–004 by Taka, Nov 25); tc-005–011 fully reviewed by Alex Nov 27, with the earlier AI comparison and limited human spot checks preserved in each case’s review history; 5 held-out cases in `heldout/` (AI-prepared from the sources, checked by Taka at the Nov 27 meeting) matched the engine on the first run (Nov 27, `heldout/first-run-20261127-1527.json`; D-21); the stored demo baseline was refreshed Nov 27 to all 16 development cases, preserving earlier snapshots | Both |
| Resident and planner workspaces, result card | Resident transfer/appointment/budget controls and detailed results connected; planner scenario/grouping/explanation pages and versioned JSON evidence downloads implemented Nov 26; Alex’s Nov 27 screenshots verify resident AI, planner scenario AI, baseline-plus-groups AI and grouped suppression; baseline/scenario/group browser checks and all five downloads verified Nov 27; resident calculation and save/reopen confirmed at 17:22 Boston; guided functional browser rehearsal completed through the three live AI paths at 17:36 Boston; timed recording rehearsal and final video remain | Alex |
| Accounts and permissions | Done (fictional, local) | Alex |
| Scenario comparison (R6) | Engine and command done with 2 scenarios (Nov 24; `scripts/compare_scenario.py`); Alex agreed Nov 26 (D-44); screen compares fixed inputs against the stored baseline, with four labels and evidence export | Engine Taka; screens Alex |
| Explanation and evaluation (R8) | Resident, scenario-comparison (P1) and baseline/group questions (P2) are connected through MIT Parley with checked evidence and fixed-text fallback. D-45–D-47 and D-49 are accepted. The historical 20-prompt run remains 19 correct, 1 missing, 0 invented, 0 wrong, with Taka-confirmed grading and prompt approval. The p16 fallback now states question uncertainty and cites the retained calculation; a separate regression replay preserves the original run. Nov 27: Alex's live resident/P1/P2 answers after the prompt clarifications were checked against their evidence; the guided functional rehearsal is complete. Remaining qualifications: explicit scenario changes are absent from the AI comparison payload, resident wording can be shorter and should distinguish supplied walking assumptions, semantic validation is incomplete. Alex accepted the revised fallback at 17:47:43.963 Boston on Nov 27. See the validation/rehearsal details below. | Explanation Taka; screens Alex |
| Grouped fictional resident checks (R9) | Counting done (Nov 25; `scripts/group_checks.py`): 120 generated fictional checks, grouped by area, time band or purpose, groups under 5 hidden; Alex agreed Nov 26 (D-48); screen and export connected, with fixed k=5 and suppressed groups excluded; Alex’s Nov 27 browser screenshots verify area grouping (120 shown, 0 hidden groups) and all three dimensions (0 shown, 66 hidden groups); private resident saves remain separate | Counting Taka; screen Alex |
| ODPT public version | Not started | To assign |
| Report and change search (ODPT) | Not started (open: D-31–D-34) | To assign |

**Journey correctness against proposal.pdf, slide 6: met.** All 21 cases (16 development cases and 5 held-out
cases) have recorded human review and agree with their recorded expected fields on the audited data snapshot.
Alex confirmed tc-005–011 individually on Nov 27, completing the seven-case review; all earlier review notes
are preserved. All seven existing journey-comparison tests passed together after the final confirmation
(Nov 27: 7 passed in 1.04 seconds). The five held-out cases were reviewed by Taka before their matching first run. This satisfies
"20–30 manually checked cases agree, including a held-out subset" for the recorded cases and fields; it is not
a guarantee of actual travel or proof of correctness for all possible outings.

The other proposal slide 6 checks, reviewed Nov 27:

| Check | Evidence and remaining work |
|---|---|
| Scenario integrity | Met for the two agreed changes on the current 16-case baseline. Repeated runs produce identical evidence: s1 worsens hc-001 and tc-001 (0 improved, 2 worsened, 13 unchanged, 1 unresolved); s2 improves hc-002 (1 improved, 0 worsened, 14 unchanged, 1 unresolved). The stored baseline stays identical. Alex confirmed both browser comparisons and downloaded the evidence; both files exactly match recomputation. |
| AI reliability | The historical 20-prompt evaluation remains 19 correct, 1 missing, 0 invented and 0 wrong displayed answers. All 19 AI replies cite evidence and state uncertainty. The general question fallback now explicitly says it cannot provide a verified answer, cites its deterministic summary and states uncertainty; 12 new regression cases and a separate p16 replay verify the fix. Alex explicitly accepted the revised fallback Nov 27 at 17:47:43.963 Boston; this records acceptance of the corrected behavior, not a new per-row grade, a change to the old p16 grade or a fresh 20-prompt live evaluation. Excessive uncertainty remains a usefulness concern. |
| Access control | UI/API role and record-ownership tests cover private records; integrated tests cover scenario/explanation/export/group route roles and scenario/explanation CSRF checks. The app exposes no AI action tools, so the proposal's literal AI-tool test portion has not been demonstrated and must be qualified as not applicable to the implemented architecture; do not claim AI-tool tests passed. |
| Usability + repeatability | Alex confirmed three testers are available on Nov 27 at 17:59:54.402 Boston. Their sessions and another student's same-snapshot README reproduction remain pending; Taka will facilitate the separate reproduction exercise (Alex, Nov 27 at 18:09:19.049 Boston). Use the [participant/facilitator protocol](units/midpoint-workspaces.md#proxy-user-sessions-and-independent-reproduction). AI-assisted checks and the builder's rehearsal do not satisfy these human checks. |

Nov 27 guided browser rehearsal: Alex confirmed the 16-case baseline (8/7/1), both scenario comparisons, and
area grouping (120 shown, 0 hidden) plus the combined grouping (0 shown, 66 hidden). All five actual browser
downloads in the local Project folder exactly match the saved/recomputed evidence; the suppressed export contains
no group rows. Generated downloads are ignored by Git. Browser automation stopped because it could not verify
the Windows browser URL, so these screen observations are Alex's confirmations, supported by file checks.
An ERR_CACHE_MISS on a scenario POST page was resolved by navigating directly to the grouped-check GET URL.
Alex confirmed the resident tc-006 rehearsal at 17:22:27.081 Boston: the December 3 clinic outing matched
arrival 09:15, appointment/activity 10:00–11:00, home 11:57, and ¥600 cash or ¥500 day pass; saving and reopening
the private outing worked. The guided functional browser rehearsal is complete; a timed recording rehearsal, final approximately 3.5-minute video and independent proxy-user/reproduction checks remain.

After the fallback clarification and neutral "Class project prototype" footer wording, the full existing suite
plus new regression cases passed: **322 passed in 237.49 seconds** (Nov 27, no skips). This is a software-test
count, not a reference-outing count. The local server was restarted with these changes.

In the guided AI review, Alex observed the new explicit-uncertainty fallback and citations on both planner
paths. A restricted server process could not reach Parley; an outside-sandbox provider check succeeded and
the server was restarted with network access. Alex then observed a live baseline-plus-area answer with the
correct Matsuida count (22/31) separated from reference outings; it also added a derived share comparison.
A separate live scenario diagnostic returned the correct worsened pair, but its "only bus" phrasing was not
explicitly established by the supplied data. The three prompts were clarified to forbid derived statistics and
unsupported uniqueness claims and keep uncertainty relevant; 73 explanation/evaluation tests passed in 4.63
seconds after this prompt-only edit. Fresh live planner review of these clarified prompts was completed with Alex's supplied answers at 17:36:01.483 Boston. The guards
and engine were not weakened or changed, and model instructions are not a semantic guarantee.

After restarting with the clarified prompts, Alex supplied the live resident tc-006 explanation at
17:28:23.107 Boston. Its outward/appointment/return times, adult fare, pass price and discount caveat match
the prepared result, and all cited fields exist. Alex also observed Forbidden when resident-a directly opened
`/planner`. This confirms that browser role boundary, not every permission test or proxy-user usability.
The resident wording still merits care: zero walking is the user's supplied assumption, and the pass price
comes from the official city guidance retained with the result rather than GTFS fare tables. The answer's
discount detail and four unknowns are more verbose than the core appointment/fare question needs.
Alex supplied the clarified P1/P2 answers at 17:36:01.483 Boston: hc-001/tc-001 worsening, all stated journey times and Matsuida's 22/31 match the current evidence; all 19 P1 and 5 P2 cited paths exist. Neither answer repeats the unsupported uniqueness or derived-share comparison. P1 appropriately reports that its comparison payload omits the explicit removed-trip definition, although the export contains it. This is a known payload/usefulness limitation, not a wrong calculation. The three live explanation paths and the guided functional rehearsal are verified; historical grades remain unchanged.

Final validation figures on the audited snapshot (Nov 27):

- M1: the five held-out cases matched all frozen expected fields on their recorded first run: 5/5 statuses and
  4/4 frozen reason codes. ax-001 deliberately froze only status; its failure reason is described in the pre-run
  narrative. No held-out case was rerun for this review.
- M2: 1/16 development outings is unable to determine (6.25%); the other outcomes are 8 works by timetable and
  7 no suitable journey.
- M3: 16/16 prepared results contain source, retrieval date and assumptions, also present in the rendered
  provenance/result components. This is data/component verification, separate from the human browser rehearsal.
- M4: the six frozen human scenario expectations match for each of the two scenarios (6/6 each). The ten
  additional development cases have no frozen human scenario labels; do not claim 16/16 manually checked labels.
- M5: 0/18 directional journey fares are unknown across nine complete priced round trips, including the
  over-budget tc-004. Seven outings have no complete priced round trip and are excluded, not counted as free.
- M7: another student's same-snapshot reproduction remains pending, to be facilitated by Taka; AI-assisted checks are not a substitute.

### Review the integrated screens (Nov 26)

Restart the local server after code changes. Keep the existing accounts; do not rerun account setup.
Resident: `/resident` → review → calculate → optional explanation/question or private save.
Planner: `/planner` for the saved baseline, `/planner/scenarios` for the two agreed changes, and
`/planner/groups` for the generated fictional checks. Each planner page offers a JSON evidence download.
AI runs only when **Explain / ask** is submitted. `serve.py` reads the same optional `LWD_AI_*` settings as the
CLI; without the optional dependency or settings, deterministic results and fixed explanations still work.
Questions are about the displayed evidence; conversation history is not persisted.

The main local store now holds all 16 development outings, prepared Nov 27 at 16:33 Boston. Its baseline ID is
`aa62bad080cbb5a2f1fc675e9d864998774551c7ad939e0b0c860da0eb65ad74`. Earlier snapshots are retained.
To explicitly prepare or reuse the baseline after a data/input change, run:

```powershell
.\.venv\Scripts\python.exe scripts/prepare_demo.py --db data/lwd.sqlite --store data/app.sqlite
```

The five `heldout/ax-001.json` through `ax-005.json` cases were reviewed by Taka on Nov 27 at 15:26 Boston;
all matched their frozen expectations on the first engine run at 15:27. Completion is recorded in
`heldout/manifest.json` and `heldout/first-run-20261127-1527.json`; the case files retain their pre-run metadata
to preserve the original hashes. Keep this evaluation evidence separate from development baseline preparation.
The walking cases test supplied minutes; the accepted class scope has no walking-limit setting. D-50 is accepted by both: Taka approved Nov 27 and Alex explicitly approved Nov 27 at 17:47:43.963 Boston. Professor access is deferred at Alex’s request.

HTTP smoke checks on an isolated 16-case baseline reproduced the scenario effects: s1 gave 0 improved,
2 worsened, 13 unchanged and 1 unresolved; s2 gave 1 improved, 0 worsened, 14 unchanged and 1 unresolved.
The source baseline stayed identical. Area/time/purpose grouping each showed 120 checks; combining all three
suppressed all 66 small groups, correctly showing zero checks rather than exposing their sizes.

### Developer notes (moved from the README)

`--romaji` adds romanized official kana readings for the class demonstration; it does not translate stop names.
Leave it off for Japanese names only. The command-line checker remains available:

```powershell
.\.venv\Scripts\python.exe scripts/check_outing.py outings/hc-001.json --romaji
.\.venv\Scripts\python.exe -m pytest -q
```

If using an existing `uv` workflow, `uv sync` and `uv run python ...` / `uv run pytest` are alternatives to the
environment commands above. Do not run the account-setup step again simply to switch launchers.

#### Windows: pytest temporary-folder permissions

If many tests report setup errors with `PermissionError` or `Access is denied` under a `pytest-of-...`
temporary folder, another Windows account (including a coding sandbox) may own that folder. From `Project`,
run the same tests with a new temporary directory created by your own terminal:

```powershell
$testTemp = Join-Path $env:TEMP ('lwd-pytest-' + [guid]::NewGuid().ToString('N'))
.\.venv\Scripts\python.exe -m pytest -q --basetemp "$testTemp" -p no:cacheprovider
```

Run both lines together each time to generate a fresh path. `--basetemp` clears an existing target before
use, so keep this unique temporary path; never substitute the project, `data`, or your whole Temp folder.
This uses fresh fixture storage and disables pytest's result cache for this run, since `.pytest_cache` may
also belong to the other account. All tests still run. Keep the app server running in its separate terminal.
If errors remain, inspect the first traceback rather than treating the summary count as separate defects.

#### AI explanation (optional, R8)

The explanation uses the MIT Parley API (free monthly credit for MIT graduate students; D-45). Without it, every
result still shows its fixed reason. To turn it on: create a key at https://parley.mit.edu/ ("Parley API"), put these
three lines in a `.env` file at the repository root (it is git-ignored; never commit or share the key), and install
the optional extra. For this Windows PowerShell environment, use `.\.venv\Scripts\python.exe -m pip install -e ".[ai]"`; the `uv` commands below are an alternative:

```
LWD_AI_API_KEY=sk-parley-v1-...
LWD_AI_BASE_URL=https://parley.api.mit.edu
LWD_AI_MODEL=claude-opus-5-5
```

```
uv sync --extra ai
uv run --extra ai python scripts/explain_outing.py outings/tc-001.json
uv run --extra ai python scripts/explain_outing.py outings/tc-001.json --question "..." --lang en
```

For the planner, `--explain` on the scenario command explains what the change does to the reference outings (P1;
D-46); without the AI it prints a fixed summary:

```
uv run --extra ai python scripts/compare_scenario.py scenarios/s1-remove-ks-1135.json --explain
```

### Data snapshot and repeatability

The audited midpoint snapshot was retrieved **November 19, 2026, 09:01:05 UTC** (04:01:05 Boston), 85,000 bytes.
Its version is `2026/03/02改正-見える化ver2.6e`. The feed declares itself valid **May 15, 2026–March 31, 2027**
(`feed_info.txt` feed_start_date and feed_end_date, published by Annaka City, and the same dates in `calendar.txt`).
These dates appear only in the data: the city's PDF timetables say "as of June 1, 2026" and give no end date, and
March 31 is the fiscal year-end. So the end date is the period the data cover, not an announced end of the
timetable. The engine treats dates outside it as unknown, not as days without buses. SHA256:

```text
9977c46c8d03c473f584535df103977f6c2ee25daa6abfe84307a45eb6b171a5
```

The download and its provenance manifest live in `data/raw/annaka/`. A new download may have different content.
To reuse the retained audited ZIP and manifest without downloading again, then prepare its baseline:

```powershell
.\.venv\Scripts\python.exe scripts/fetch_gtfs.py --from-disk
.\.venv\Scripts\python.exe scripts/prepare_demo.py --db data/lwd.sqlite --store data/app.sqlite
```

The re-import checks the ZIP against its manifest and preserves the original retrieval timestamp. Reference tests
use the reviewed feed hash; changed data require a new source review, not silently changed expected answers.
Tests needing real data skip when that database is absent. Human confirmation and software tests are separate
evidence. The test count is not the number of hand-checked outings.

## Class-final target

What we build for Dec 3 is in [build-brief.md](build-brief.md) §2 and §4; what works now is in
[Current status](#current-status) above. The scope is open to the Dec 3 cut line (D-16 in the build brief's register).

**Checkpoints for the build order (D-37), brought forward on Nov 20:** everything that was planned for Nov 30 and
Dec 1–2 is now due by the Nov 27 meeting. Nov 28–Dec 2 is kept as a buffer.

| By | Done | Who | If late |
|---|---|---|---|
| Nov 22 | Tier 1 engine: transfers (R3a, D-38), appointment times (R2, D-41) and fares (R3c); the Tomaru Danchi case hand-checked | Taka | — |
| Nov 23 | First resident AI (R8a–R8c); R6 engine with 2 timetable changes; R6 screens ready | Taka; Alex | — |
| Nov 24 | **Freeze** the reference outings (15, including Alex's 5 held out) and the scenarios; all of Tier 1 works | Both | If Tier 1 is not done, Tier 3 goes back to "present as limits" |
| Nov 25 | Tier 2: planner AI explains a comparison, export, 10-prompt evaluation; held-out check | Both | Unfinished items are "next stage" in the video |
| Nov 26 (Thanksgiving) | Tier 3: grouped checks (R9), more cases, planner questions, 20-prompt evaluation; 3 proxy users booked | Both | Same |
| Nov 27 meeting | hc-003–005 human check; everything integrated; someone else reproduces from the README; proxy tests; record the video | Both (video Alex) | — |
| Nov 28–Dec 2 | Buffer: fixes and re-recording only. Taka has the interview on Dec 2 | — | — |
| Dec 3 | Submit (Alex) | Alex | — |

**Scheduling:** the meeting table and hours below are the earlier allocation. Work between meetings follows the
checkpoints above; review by the other person still applies.

## Before and at the Nov 27 meeting

Proposed by Taka on Nov 25 (decision log, 17:37). If you are an AI tool working for Alex, start here; the owners and
status of each unit are in [Current status](#current-status).

**For Alex to do by Nov 27**

1. **Repository access:** defer any invitation until Alex decides at the end whether to share access (Alex, Nov 26 13:40:29.074).
2. **The 5 held-out cases (D-21):** write each expected result from the city's PDFs before running the engine.
   Cover the other professor's four angles: the last return bus, transfers, walking limits and timetable validity
   boundaries (for example the last valid day, 2027-03-31).
3. **Screens:** R6 comparison, R8 explanation (resident and planner) and the R9 grouped view; the export (R15b).
4. **Read D-44 to D-49** in the build brief's register and agree or object. An AI tool cannot agree for Alex.
5. **Reproduce from the README on Windows,** to meet "someone else reproduces from the README".

**At the Nov 27 meeting (10:00–12:00)**

1. Agree D-44 to D-49.
2. Connect Alex's screens to the engine; run the 5 held-out cases for the first time and compare.
3. Proxy user tests, or choose when in the Nov 28–Dec 2 buffer to run them.
4. Taka's view that the AI explanations say "not known" too often: how to treat it in the video and final.
5. Check how the other professor's feedback is answered; go through the Dec 3 deliverables.

## Existing meetings until the class final (Dec 3; additional work to schedule)

| When                                    | What we do together                                                                                                                                                                                                                               | Requirements                                                                | Taka's homework                                | Alex's homework                                                                        |
| --------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------- | ---------------------------------------------- | -------------------------------------------------------------------------------------- |
| **Nov 13, 15:30–17:00**          | Check one outing by hand; result format; route data import; outward journey check                                                                                                                                                                 | R5 (first case), R2 (input format), R4 (format), **R1**, R3 (outward) | None                                           | None                                                                                   |
| **Nov 18, 16:00–17:30**          | Run one outing end to end on the real data (outward, activity, return) and show it as command output; compare with the hand-checked results; video script and what the Code and Demo parts show; decide the R3 approval points the midpoint needs | R3 (first version), R5, R7                                            | None                                           | Record and submit the midpoint video, 1h                                               |
| **Nov 19**                        | **Class midpoint**: submit the repository link and a video of about 4 minutes (Alex submits)                                                                                                                                                | R1, R4; R2, R3 (first version); R5, R7 (in part)                            | —                                             | —                                                                                     |
| **Nov 20, 3h (start to confirm)** | Midpoint feedback; remaining R3 approval points; all five outings; result card; test outing set                                                                                                                                                   | R5 (five-case checkpoint), R4, R7                                     | None                                           | Continue the screens, 3h                                                               |
| **Nov 27, 10:00–12:00**          | Scenario comparison; screens; user test preparation                                                                                                                                                                                               | **R6**, R2 (input screen), R4, R7                                     | Fixes, 2h; help with user tests, 1h (optional) | User tests, 1.5h; README (install, run, understand the project), 1h; final video, 1.5h |
| **Dec 3**                         | **Class final**: submit the full proposal implementation, the repository with its README, and a video of about 3.5 minutes (Alex submits)                                                                                                    | R1–R9 and the cross-cutting acceptance checks above                        | —                                             | —                                                                                     |
| **Subtotal**                      | **8h**                                                                                                                                                                                                                                      |                                                                             | **3h**                                   | **8h**                                                                           |

The Requirements column lists the requirements each meeting works on. **Bold** means the meeting finishes that
requirement.

**R8** (grounded AI explanation and evaluation) and **R9** are part of the Dec 3 target. Neither has a complete
allocation in this earlier meeting table. Add time and assign owners; R8 is no longer a class stretch goal.
R6 remains a central demonstration: show both journeys helped and journeys harmed by a change.

## After the class final (rough estimate)

| Stage                            | What we do together                                               | Taka's homework                                                     | Alex's homework                      |
| -------------------------------- | ----------------------------------------------------------------- | ------------------------------------------------------------------- | ------------------------------------ |
| **Decide the ODPT scope**  | About 3h: review the class version and agree what to build        | None                                                                | None                                 |
| **Build the ODPT version** | About 6h: Anna-car, ride logs, public version without login       | Check the ride logs, 2h                                             | None                                 |
| **Finish and submit**      | About 6h: finish the screens, collect video material, final check | Polish the screens, 2h; description and data list, 2h; submit, 0.5h | Video and PDF, 4h; final check, 0.5h |
| **Subtotal**               | **About 15h**                                               | **About 6.5h**                                                | **About 4.5h**                 |

## Total

|                | Meetings  | Homework    | Total       |
| -------------- | --------- | ----------- | ----------- |
| **Taka** | About 23h | About 9.5h  | About 32.5h |
| **Alex** | About 23h | About 12.5h | About 35.5h |

**Each meeting:** the first 15 minutes set what we will build and what "done" means. In the main session, one person
operates the AI and the other checks the work, switching halfway. The last 15 minutes check what works and set the
next small tasks.

**Main areas:** Taka takes data, the engine, comparison, fixes, and the ODPT features and public release. Alex takes
the screen foundation, design decisions, presentations and documents.

## The midpoint (Nov 19)

Submitted on Nov 19 (repository link and a 4:21 video, by Alex). What it showed is in [Current status](#current-status) and
[midpoint-video.md](midpoint-video.md).

## Ready for the final (Dec 3)

**What to submit** (from the professor):

- A working, polished implementation
- The GitHub repository: complete source code and a README explaining how to install, run and understand the
  project
- A video of about 3.5 minutes: the problem, the technology, the code, a working demonstration, and important
  risks or limitations

**What the professor asks us to keep in mind:** focus on what we have actually built, not what we intend to build.
Show the strongest results and keep the video concise: clarity and substance matter more than production quality.
The project need not be overly complex; a well-executed project is better than an ambitious but incomplete one.
Build something meaningful, demonstrate that it works, and explain our engineering decisions: the decision logs in
`docs/units/` are the source for this.

**Video templates:** the professor's [template folder](https://drive.google.com/drive/folders/1yDLCaEDst3Ea3OC3vXn0kaRalhwCXSeP?usp=share_link)
provides suggested structure and timing; use it as a guide. These submission instructions and the link were
re-shared by Alex on Nov 27; they do not change the agreed feature scope or count unfinished checks as complete.

**Done when:** someone other than the person who wrote the README can follow its install and run steps on a fresh
copy of the repository.

## Still to confirm

- **Work plan to the class final and ODPT (a meeting topic):** first decide how many hours the work needs, how we
  divide it, and how we make decisions. Only then set dates: meeting start times (meetings end by 18:00), Dec 25
  and Jan 1, extra work sessions or a narrower ODPT scope, and who submits ODPT. Taka cannot work on Dec 2
  (promotion interview), Dec 19–25 (travel) or Jan 8–10 (conference in Washington), so the ODPT entry should be
  finished by Jan 7; the deadline is Jan 11, 09:59 Boston time. Alex is away Dec 14–21 (Canada) and works remotely
  from Singapore Dec 23–Jan 15 (13 hours ahead of Boston). Thomas is busy this term.
- **Repository access for the professors:** the other professor could not open the repository (it is private).
  Alex owns it and decides whether to invite them or how to share it before Dec 3. A private repository can be
  cloned by invited collaborators; the choices are to invite people to this repository, or to publish a clean
  submission copy (see "Publishing").
- **Task 3, reproduction from the README (M7):** on Nov 27 Taka ran the README's macOS steps in Taka's own working
  folder, and they worked. M7 requires someone outside the team using a fresh clone, so this does not meet it as
  defined. Decide whether to ask someone outside the team, or to count it as a team member's manual reproduction
  (which changes M7 in the build brief and needs both).
- **Planner screens after Dec 3 (ODPT; not for the class final):** Taka's notes after trying the screens
  ([workspaces decision log](units/midpoint-workspaces.md#decision-log), Nov 27 23:21): a clearer baseline map
  without the start-stop markers; scenario results as shares or a chart rather than a small line of counts, with
  the reason for each change; a way for the planner to create changes; a clear purpose for the groups page, with
  "area" labelled as the origin district. Proposed by Claude Code (Nov 28): merge the baseline and groups into one
  map-based planner overview, keeping hand-checked and fictional outings clearly apart; run timetable changes over
  the 120 fictional checks as well as the 16 outings; add an AI summary of patterns that suggests possible changes,
  and population or flow statistics. None of this is decided.
- **Held-out evidence (D-21):** use the frozen cases and first-run record when explaining the last return bus,
  transfers, supplied walking and validity boundaries; current completion and coverage are in [Current status](#current-status).
- **Publishing:** if the repository has to be public, publish a clean copy rather than this one, because removed
  files stay in the git history.

## Decision log

Newest first. Old entries are not rewritten.

### 2026-11-28 00:04 — Agenda items from trying the demo (Taka)

- **Question:** Taka asked to add the planner-screen improvement ideas, and the open points on access and Task 3,
  to the topics for future meetings.
- **Recorded:** three items under "Still to confirm": repository access options, how to count Task 3 (M7), and
  planner-screen ideas for after Dec 3. Nothing decided; no register row until decided.
- **Body changes:** "Still to confirm" in both languages.

### 2026-11-27 17:51:12.566 — Remaining class-final work after the rehearsal

- **Question:** Alex asked what remains after approving D-50 and the revised fallback.
- **Review:** the README supplies current status; an old checkpoint here still said no case covered the last
  valid day, although ax-004's frozen input covers 2027-03-31.
- **Wording change:** replace that outdated checkpoint with a reference to frozen evidence and README; retain
  dated history. This does not add cases, features, approval requirements or a new scope decision.

### 2026-11-27 14:28:14.623 — Final submission guidance re-shared by Alex

- **Question:** record the professor's final-project instructions before publishing the local work.
- **Recorded:** a polished implementation, complete GitHub source and an install/run/project README, and an
  approximately 3.5-minute video of the strongest finished results: problem, technology, code, working demonstration,
  and important risks or limitations. Use the supplied video templates as a guide; prioritise clarity and substance
  over production quality, avoid needless complexity, and explain engineering decisions.
- **Body changes:** expanded the reminders and added the template-folder link under "Ready for the final";
  no scope change or validation approval.

### 2026-11-25 17:37 — What Alex does before Nov 27 and the meeting agenda (Taka)

- **Question:** where do we record what Alex should do before the Nov 27 meeting and what the meeting covers, so
  that Alex's AI tool finds it after a pull? (Taka, 17:35)
- **Considered:** the prompt log (rules keep lists out of it), a new section in the README (status only), or this
  plan.
- **Decided:** a section "Before and at the Nov 27 meeting" in this plan, as drafted by Claude Code and approved by
  Taka (17:37, "それで書いてプッシュして"). Alex has not yet agreed to the list.
- **Body changes:** the new section.

### 2026-11-25 17:21 — Feedback from another professor on the midpoint (recorded by Claude Code, asked by Taka)

- **Question:** what does the other professor's feedback (shared by Alex on Nov 22, based on the midpoint video
  transcript) ask for, and how far does the current work meet it?
- **Feedback, in short:** the whole-outing focus and the line between a failed trip and an unknown result are good,
  as is keeping resident records apart from the planner's fixed baseline. Finish the human checks on all reference
  outings, then add held-out cases on the last return bus, transfers, walking limits and timetable validity
  boundaries. Keep outing conditions fixed when comparing scenarios, show gains and losses, and keep test outings
  apart from claims about demand. Put the core checks and a repeatable setup before more features. Make each AI
  statement trace to the engine's result. The repository could not be opened.
- **Against the current state (Nov 25):** human checks done for all 16 cases (tc-005 to tc-011 by spot check);
  R6 already compares the same outings and counts gains and losses; outings and R9 checks are labelled fictional;
  the AI's answers are checked against the data (D-45, D-47). Open: the held-out cases (Alex), repository access
  (the repository is private; Alex), and reproduction from the README by someone else.
- **Decided:** nothing; the two open points are added to "Still to confirm" and the hc-003–005 point removed
  (done Nov 25).
- **Body changes:** "Still to confirm".

### 2026-11-24 12:55 — Appointment times moved to Tier 1 (D-41)

- **Decided:** appointment times are built with R3a (build brief D-41; Taka and Alex).
- **Body changes:** the Nov 22 checkpoint adds appointment times; the Nov 25 checkpoint drops them.

### 2026-11-20 18:10 — Checkpoints brought forward to Nov 27 (Taka)

- **Decided:** what was planned for Nov 30 and Dec 1–2 is now due by the Nov 27 meeting; the freeze moves from Nov
  25 to Nov 24; Nov 28–Dec 2 becomes a buffer.
- **Body changes:** the checkpoint table (now with owners) and the scheduling paragraph. Supersedes the 17:35 entry's
  dates.

### 2026-11-20 17:50 — Video decided; hc-003–005 at the Nov 27 meeting

- **Decided:** the video stays in git and the Dec 3 video is not committed for now (build brief D-18); hc-003–005
  are checked at the Nov 27 meeting (D-21).
- **Body changes:** "Still to confirm" drops the video item and updates the hc-003–005 item.

### 2026-11-20 17:35 — Checkpoints for the build order (D-37)

- **Decided:** Tiers 1–3 by Dec 3 in order (build brief D-37); checkpoints Nov 24, 25, 27, 30 and Dec 1–3.
- **Body changes:** "Class-final target" adds the checkpoint table.

### 2026-11-20 17:09 — Plan trimmed to schedule, owners and hours (D-35)

- **Question:** where do scope and status go now that the revised build brief is adopted?
- **Decided:** scope and the Dec 3 target list moved to build-brief.md §2 and §4; status and what the midpoint
  showed are in README.md; this file keeps schedule, owners, hours and "still to confirm" (D-35, Taka and Alex).
- **Body changes:** "Current class-final target" became "Class-final target" (a pointer plus the scheduling
  paragraph); "Ready for the midpoint" became a short "The midpoint (Nov 19)". The old text is in git history.

### 2026-11-19 14:16 — "Still to confirm" brought up to date (Taka)

- **Question:** which items in "Still to confirm" are still open, and what to add from today.
- **Decided:** the Nov 19 submission, the video template link and the professor's repository access are done, so
  they are removed. Meeting start times, Dec 25 / Jan 1 and the ODPT time question become one meeting topic: hours,
  division and how we decide come first, dates after. Taka's unavailable dates are recorded; ODPT to be finished by
  Jan 7. The video in git is a meeting topic. hc-003–005 are checked by a person at the end, by either of us.
  Publishing a clean copy stays. The timetable version labels were checked (see the
  [reference-check decision log](units/midpoint-reference-checks.md#decision-log)).
- **Open:** what "ride logs" in the ODPT build stage means.
- **Body changes:** "Still to confirm".

### 2026-11-19 08:01:21.652 — Publish the midpoint work and video on main (authorized by Alex)

- **Question:** push the current changes to GitHub and include the video in the repository.
- **Considered:** the existing shared `main` branch, the 4:21 MP4 in the repository folder, the companion risks slide, the successful 145-test run and the exclusion of local credentials, databases and downloaded data.
- **Decided:** commit the midpoint implementation, tests, documentation, MP4 and risks slide together on `main`; fetch before pushing and preserve any collaborator changes. The app remains a local demo and repository visibility is unchanged.
- **Body changes:** replaced the obsolete local-only publication restriction with the new authorization and linked the recording and slide from this plan and README.

### 2026-11-19 03:57:50.209 — Original midpoint workflow brought forward (authorized by Alex)

- **Question:** implement the proposal's engine, both workspaces, role checks and baseline map before the video?
- **Considered:** the later command-only plan left these midpoint commitments unfulfilled; the direct-bus engine could be reused.
- **Decided:** implement the local workflow now, freeze the midpoint inputs/source, and record five-case evidence with its human-review status. Preserve the full Dec 3 target and earlier decisions.
- **Body changes:** replaced the midpoint recording checklist; linked the [workspace contract and verification](units/midpoint-workspaces.md) and [reference audit](units/midpoint-reference-checks.md). Local only on `main`; no commit or push.

### 2026-11-19 03:40:58.919 — Phantom submissions for the planner demo (proposal; implementation not approved)

- **Question:** at 03:33:14.190, Alex checked that fictional resident submissions would update grouped planner
  information and support testing changes that help some outings and harm others; at 03:40:58.919, Alex proposed
  "phantom entries" for the Dec 3 demo. Times are Boston time, recovered from this Codex session record.
- **Considered:** keep the hand-checked validation set stable; introduce a separate reproducible batch of fictional
  demo outings; calculate and group their results; compare the same demo outings against the baseline timetable
  and a hypothetical changed timetable. Aggregate counts alone lack the dates, stops and constraints the engine
  needs, so the proposed demo would retain synthetic inputs as fixtures, not expose residents' private itineraries
  to the planner. Keep the aggregate results separate from the predefined test-outing results and label counts
  as checks, not people or actual demand.
- **Decided / open:** the explanation of the intended planner workflow was acknowledged at 03:37:20.952. The
  phantom-entry mechanism is still a proposal: its fixtures, submission/update trigger and implementation have
  not been approved or built. It would support R9's aggregate view and R6's comparison; no new automatic update
  behavior is claimed as implemented. Actual bus-service changes remain outside the app.
- **Body changes:** none for this proposal; this entry records the discussion for the prompt-log backfill.

### 2026-11-19 — Full proposal class scope is the Dec 3 target (decided by Alex)

- **Question:** is reducing scope still the direction in the Nov 18 16:50 entry?
- **Considered:** the five original proposal documents, the implemented Nov 18 additions, and the later R9 decision.
- **Decided:** Alex confirmed working towards the full class-final proposal scope by Dec 3 for the demo,
  presentation and video. Keep the class/ODPT boundary. Accounts, planner map and AI evaluation are final work,
  not optional omissions. Ownership, sequencing and additional hours remain planning work; no new availability
  has been assumed. The 20–30-case working target covers the stricter sources; their 10–15/20–30 difference is
  recorded above.
- **Body changes:** added the current target and acceptance checklist; updated the final requirements and R8/R9
  scheduling notes; distinguished the earlier meeting budget and midpoint list from later progress. Updated the
  build brief to agree. No code or source proposal files changed.

### 2026-11-19 02:52:25.601 — Progress against the original Nov 19 midpoint targets (review)

- **Question:** how does the current implementation compare with the plan made before Nov 18?
- **Reviewed:** the local code, tests, outing files and later decision records. Against that earlier scope, R1 and
  R4 are implemented for the selected services; R2/R3 have a first version with direct buses, given walking
  minutes, command output and minimal resident/planner pages. R5 has two documented hand-checked outings plus
  a walking variant, rather than the full five-case milestone or a held-out set. R7 exposes assumptions and a
  feed/version identifier, but not explicit retrieval/validity dates with every result. R6 and R9 are not built;
  R8 has template explanations but no AI integration/evaluation. The later full-proposal decision above expands
  the final target; this review is not a claim that those expanded requirements are complete.
- **Verification limits:** the R3 decision log records 51 passing tests on Nov 18; Codex did not rerun them during
  this review, and the local checkout had no downloaded timetable database.
- **Decided / body changes:** no scope decision or edits were made during the review; recorded here retrospectively
  at Alex's request to backfill this session's prompts. Time is the original prompt's Boston timestamp.

### 2026-11-18 17:36 — R9 added for the class final (decided)

- The planner will also see grouped checks from fictional resident submissions by Dec 3. Details and rules in the
  [build brief decision log](build-brief.md#decision-log). Not scheduled yet; it adds to the hours question (16:50).
- **Body changes:** none yet (scheduling to follow).

### 2026-11-18 17:26 — Romanized stop names as a switch for the class demo (decided)

- **Question:** the class audience reads English, but the An-bus feed has no English stop names. Can we show them in
  English?
- **Found:** the feed's `translations.txt` has English only for the operator and three destination signs, but an
  official kana reading (ja-Hrkt) for every stop pole. The readings have no word breaks.
- **Considered:** A, romanize the official readings in code (from the data, but a reading, not a translation, and
  long names become one word: "Beishiamōruiriguchi"); B, our own English names for the demo stops; C, Japanese on
  screen and English in the narration.
- **Decided:** A, as a switch. `--romaji` on `scripts/check_outing.py` and `scripts/serve.py` shows
  "Minorigaoka 3 bangai (みのりが丘３番街)"; off by default, which is what the ODPT version uses (Japanese only). The
  midpoint and final videos use it on. The importer now also loads `translations.txt`; the existing zip was
  re-imported, so the retrieval date is unchanged. Display only: the result JSON and the engine are unchanged.
- **Body changes:** none (README Run lines).

### 2026-11-18 17:14 — Midpoint: plan A plus a minimal local web page (decided); search records for the planner (option, later)

- **Question 1:** with an hour left in the meeting, can we show part of what the proposal promised for the midpoint
  (16:43 entry)?
- **Decided 1:** plan A, plus a minimal local web page: a resident form (stops from a list → result card) and a
  planner table (every outing in `outings/` through the same engine). Python standard library only (`wsgiref`), run
  with `uv run python scripts/serve.py`. 3 tests; 24 pass in all. Login, roles and the map are not built; every page
  says so. The planner uses the test outings and the imported timetable only, computed each time the page opens
  (the proposal precomputes them in a batch).
- **Question 2:** can the planner see residents' searches, without personal data? Was this decided against?
- **Found 2:** it was never decided against. The proposal keeps it optional: the planner must work without residents;
  removing names is not enough to stay anonymous (coarse groups, small groups withheld, consent); searches are not
  people, and this brief excludes measuring demand.
- **Considered 2:** class version: a demo with fictional submissions (coarse area, time band, destination type),
  counts labelled "searches". Public ODPT version: a privacy design before collecting anything real.
- **Decided 2:** not now. An option for after the midpoint, to weigh with the scope question (16:50 entry).
- **Body changes:** none.

### 2026-11-18 16:50 — The proposal's scope does not fit the hours left (open, to think about later)

- **Question:** even with option A for the midpoint, can we finish everything in the 1.125 proposal by Dec 3?
- **Found (rough estimates):** the remaining proposal work is about 27–40 hours: transfers and walking 4–6 h; fares
  and a budget limit 1–2 h (the An-bus fare is a flat ¥300, but no fare table was imported); resident page 2–3 h;
  planner table 2–3 h, map +2 h; accounts and role checks with tests 4–6 h; AI explanation and 20-prompt evaluation
  4–6 h; 2–3 timetable scenarios and comparison 3–4 h; 10–15 hand-checked cases 3–5 h; proxy tests and
  reproducible README 2–3 h; labelled data refresh and saved fictional outings 1–2 h. This plan has about 16
  person-hours left (meetings 5 h × 2, homework Taka 3 h, Alex 8 h).
- **Considered:** (1) add hours; (2) narrow the scope and explain it in the video and README (keep: resident page and
  result card, 10–15 cases, scenario comparison, a simple AI explanation; shrink: one transfer, fixed walking time,
  planner table without map; decide first: accounts and role checks, which the proposal makes core); (3) both.
  Individual homework can cover the gap (about 6–12 h more each over two weeks) if: the hours are written in this
  plan; work is split by area (Taka: data, engine, comparison; Alex: screens, design, presentation; AI and accounts
  to assign); each unit still gets a review by the other person (a branch per piece of work); and the result shape
  is fixed first so screens and engine can be built in parallel.
- **Decided:** nothing yet. The proposal is Alex's submission, so Alex decides what to keep or change.
- **Body changes:** none yet.

### 2026-11-18 16:43 — Can the midpoint show what the proposal promised? (open)

- **Question:** the 1.125 proposal promises for the midpoint a working engine, both workspaces (resident and planner),
  role checks and a baseline map ([build brief decision log](build-brief.md#decision-log), gap 1). Can we build that
  today? The video is due Nov 19 and Alex records it tonight.
- **Found:**

  | Part | Now | Today? | Rough time |
  |---|---|---|---|
  | Working engine | Done (direct buses, no walking); runs from the command line on the real data | — | — |
  | Resident workspace (form → calculation → result) | None | A minimal one-page form tonight is possible | About 2 h, including plan approval and tests |
  | Planner workspace (batch → table) | None | A table only is possible, but only two test outings exist | About 1–2 h |
  | Baseline map | None | Hard today. All 167 stop poles have coordinates, but a map, display and colouring take time | 2 h or more |
  | Role checks (login and permissions) | None; whether to have login is still open | Should not be done today. A login that only looks real is not the server-side permission check the proposal describes, and showing it would mislead | Several hours, after deciding the approach |

- **Options:**
  - **A (recommended):** show honest progress. Demo: the command on the real data (two outings). Screens: wireframes
    of both workspaces, clearly labelled as the design for what comes next, never shown as working. In Next steps and
    Risks, say in one or two sentences what changed from the proposal (for example: we made the engine correct
    first; screens and permissions come before the final). This fits the professor's "focus on what you have
    actually built" and "a partial prototype is fine".
  - **B:** A, plus a minimal resident page tonight. About 2 hours, finished before Alex records. Tight; rushing risks
    skipping plan approval and tests.
  - **C:** also build the map or role checks. Not realistic today.
- **Decided:** nothing yet. To decide with Alex.
- **Body changes:** none yet.

### 2026-11-17 — Class deliverables confirmed (decided)

- **Question:** the professor sent the midpoint and final deliverables (via Alex). What changes in the plan?
- **Considered:** the professor's text; what R3 already does (the return journey works in the first version); the
  private repository; which R3 approval points the midpoint video needs.
- **Decided:** dates are Nov 19 and Dec 3. Nov 18 runs one outing end to end and plans the video; the R3
  approval points the midpoint does not need move to Nov 20. Alex records and submits the videos. The README must
  cover install, run and understanding the project. Still open: submission times, the template link, repository
  access.
- **Body changes:** dates in the intro and table; Nov 18, 19, 20, 27 and Dec 3 rows (Nov 19 now shows which
  requirements are only partly ready); a legend for the Requirements column; the midpoint section; a new final
  section; Still to confirm.

---

# 計画

いつ何を作り、誰が何をするか。何を作るかは [build-brief.md](build-brief.md) にあります。この計画は進めながら
変えます。時間は見積もりです。英語が先、日本語が後です。食い違いがあれば両方を直します。

全体は、授業の中間（11/19）、授業の最終（12/3）、ODPT の応募（1/11 09:59 ボストン）の順です。作業の大半は
定例で一緒に進めます。定例は18時までに終えます。12/11 は休みです。

## 今の状態

11/27 に README から移した（D-51）。README は外の読み手向けに書き直した。今の状態を書くのはこの節だけ（build brief 0節）。
以下は README にあったとおりで、内容は変えていない。

### 中間発表の時点の版（11/19）

この節は中間発表で見せたものの記録です。今の状態は、下の[単位ごとの状態](#単位ごとの状態1127)を見てください。

- あんバスの GTFS を、出典・取得日時・SHA256・版・有効期間とともに SQLite に取り込みます。
- 架空の住民と担当者のローカルアカウント、サーバー側の権限確認、8時間のセッションがあります。
  架空の外出を本人用に保存でき、担当者は住民一人ひとりの保存した外出を見られません。
- 住民は停留所と条件を入力し、内容を確認してから計算します。結果・前提・出典の日付を読み、自分の外出として保存できます。
- 担当者は、前もって計算し版を保存した参照外出5件を、地図と表で見ます。住民の入力は必要ありません。
- 目的地1か所、直通の便、家側と目的地側で別々に与える徒歩時間を扱います。交通の時刻はすべて日本時間です。
  徒歩は入力した仮定であり、位置から計算した経路や実測値ではありません。
- **人の確認記録がある外出は2件です。追加3件は Codex が出典と独立に照合し、人の確認は未了です。**
  未見の評価用セットではありません。[確認記録](units/midpoint-reference-checks.md)に根拠があります。

中間発表の時点では、乗り換え、運賃・予算、AI の説明、時刻表の変更比較、R9 の住民の架空データの集計はありませんでした。
合意した授業版の機能は12月3日の目標に残ります。オンデマンドは授業では余裕があれば、ODPT では対象です。
予約はしません。失敗した外出は最初の理由だけを示します。

### 単位ごとの状態（11/27）

単位とその要件は開発の方針の4節にあります。

| 単位 | 状態 | 担当 |
|---|---|---|
| リポジトリ、README、AI ツールへの指示 | 作業中。README の手順を、Claude Code が macOS の新しい clone で再現（11/25：299 件通過、AI の追加分なしで 1 件スキップ。デモのサーバーも起動）。Windows の既存作業コピーを Codex が11/26に確認：309件通過、1件スキップ（AI追加分なし）、運賃を再取り込みし、独立したHTTP試験も実施。11/27のpush前にAI追加分を導入済みの全テストを実行し、154.96秒で310件通過（未見のケースは対象外）。Windowsの新規環境と別の人による再現は未確認 | Alex |
| 時刻表の取り込み | あんバス（4路線）は完了 | Taka |
| 判定エンジン | 直通の便、与えた徒歩、乗り換え1回（R3a）、予約の時刻、運賃と予算と1日券（R3c）は完了（11/24）。11/24 より前に取り込んだデータベースには運賃がないので、`scripts/fetch_gtfs.py --from-disk` を実行する | Taka |
| 参照の外出セットと基準 | 16件、すべてエンジンと一致：hc-001〜005 と tc-001〜004 は人が全行を確認（hc-003〜005 と tc-002〜004 は Taka、11/25）。tc-005〜011はAlexが11/27に全体を確認し、以前のAI照合と限定的な抜き取り確認を各ケースの確認履歴に保存。`heldout/` の未見の5件（AI が出典から用意し、11/27 の定例で Taka が確認）は、初回の実行でエンジンと一致（11/27、`heldout/first-run-20261127-1527.json`。D-21）。11/27に保存済みデモ基準を開発用16件へ更新し、以前の版は保存 | ふたり |
| 住民と担当者の画面、結果カード | 住民の乗り換え・予約・予算入力と詳細結果、担当者の比較・集計・説明画面、版つきJSON出力を接続（11/26）。Alexの11/27の画像で住民AI・担当者の比較AI・基準＋集計AI・少数群の非表示を確認。11/27に基準・シナリオ・集計の画面と5ファイルの出力を確認。17:22ボストンに住民の計算・保存・再表示を確認。17:36ボストンまでに3つの実AI経路を含む案内付き機能確認を完了。時間を測る録画練習と最終動画は残る | Alex |
| アカウントと権限 | 完了（架空、手元） | Alex |
| シナリオ比較（R6） | エンジンとコマンドは2つのシナリオで完了（11/24、`scripts/compare_scenario.py`）。Alexが11/26に合意（D-44）。画面は保存した基準と固定入力で4分類を比較し、根拠を出力 | エンジン Taka、画面 Alex |
| 説明と評価（R8） | MIT Parleyによる住民・シナリオ比較（P1）・基準と集計への質問（P2）を画面に接続し、証拠確認と定型文を備える。D-45〜D-47・D-49は採用。過去の20問はTaka確認済みの正しい19・不足1・捏造0・誤り0のまま。p16の定型文に質問の不確実性と計算の引用を追加し、過去の実行とは別の回帰再生で確認。11/27にAlexが提示した指示明確化後の住民・P1・P2の実AI回答を証拠と照合し、案内付き機能確認を完了。残る注意：AI比較データには明示的な変更定義がなく、住民の文は短くでき徒歩を入力前提と区別すべきで、意味全体の検証は不完全。Alexが11/27 17:47:43.963ボストンに修正した定型文を明示的に受け入れました。検証・リハーサルの詳細は以下。 | 説明 Taka、画面 Alex |
| 架空の住民の判定のまとめ（R9） | 数える部分は完了（11/25、`scripts/group_checks.py`）：作った架空の判定 120件を、地域・時間帯・用事でまとめ、5件未満は隠す。Alexが11/26に合意（D-48）。画面と出力を接続。Alexの11/27のブラウザー画像で、地域別は120件表示・非表示0群、3軸の組合せは0件表示・非表示66群を確認。k=5で少数群を隠し、私的な住民履歴は混ぜない | 数える部分 Taka、画面 Alex |
| ODPT の公開版 | 未着手 | 未定 |
| 知らせる機能と変更の探索（ODPT） | 未着手（未決：D-31〜D-34） | 未定 |

**proposal.pdfの6枚目に対する移動判定の確認：達成。** 開発用16件と未見5件の計21件すべてに人の確認が記録され、監査済み
データで記録した期待値の項目と一致しています。Alexが11/27にtc-005〜011を個別に確認し、7件の確認を完了しました。以前の
確認記録は保存しています。最終確認後に既存の移動比較テスト7件をまとめて実行し、1.04秒ですべて通過しました（11/27）。
未見5件はTakaが確認してから初回の実行で一致しました。記録したケースと項目について、
「未見の一部を含む、手作業で確認した20〜30件が一致」という条件を満たしています。実際の移動の保証や、あらゆる外出の
正しさの証明ではありません。

提案書6枚目の残りの条件（11/27確認）：

| 確認項目 | 証拠と残る作業 |
|---|---|
| シナリオの整合性 | 現在の16件の基準で合意した2変更について達成。繰り返し実行で同一の証拠となり、s1はhc-001・tc-001が悪化（改善0・悪化2・不変13・未解決1）、s2はhc-002が改善（改善1・悪化0・不変14・未解決1）。保存済み基準は不変。Alexがブラウザーの両比較とダウンロードを確認し、2ファイルとも再計算と完全一致しました。 |
| AIの信頼性 | 過去の20問評価の表示回答は正しい19・不足1・捏造0・誤り0のまま。AIの19回答は引用と不確実性を示します。質問に対する汎用の定型文を修正し、確認済みの回答を返せない旨、既存計算の引用、不確実性を明示します。新規回帰12件と別のp16再生記録で修正を検証。Alexが11/27 17:47:43.963ボストンに修正した定型文を明示的に受け入れました。修正した動作の受け入れであり、各行の新しい採点、過去のp16採点の変更、新しい20問の実AI評価ではありません。不明点の多さは有用性の課題です。 |
| アクセス制御 | UI/APIで役割と記録の所有者をテストし、統合テストでシナリオ・説明・出力・集計の役割制限と、シナリオ・説明のCSRF確認を行います。AIが操作するツールは実装していないため、提案書にあるAIツール権限テストの部分は実証していません。現構成では対象外と明記し、「AIツールのテストが通過」とは言いません。 |
| 使いやすさと再現性 | Alexが11/27 17:59:54.402ボストンにテスター3人を確保できていると回答。実際のセッションと、別の学生による同じデータ版からのREADME再現は未完了。独立した再現の進行はTakaが担当します（Alex、11/27 18:09:19.049ボストン）。[参加者・進行役の手順](units/midpoint-workspaces.md#proxy-user-sessions-and-independent-reproduction)を使う。AIや開発者のリハーサルは、この人による確認の代わりにはなりません。 |

11/27の案内付きブラウザー確認で、Alexが16件の基準（8/7/1）、両シナリオ、地域別（表示120・非表示0）と
3軸の組合せ（表示0・非表示66）を確認。Projectフォルダーへ実際にダウンロードした5ファイルは保存・再計算した証拠と
完全一致し、非表示群の出力には群の行がありません。ダウンロードはGit対象外。WindowsのURLを検証できず自動操作が停止したため、
画面はAlexの確認で、ファイル検証を併用しています。シナリオのPOST画面で起きたERR_CACHE_MISSは、集計のGET URLを直接開いて解消。
Alexが17:22:27.081ボストンに住民のtc-006確認を完了：12/3の通院で到着09:15、予約・活動10:00〜11:00、帰宅11:57、
現金600円または1日券500円が一致し、私的な外出の保存と再表示も成功。案内付きのブラウザー機能確認は完了。時間を測る録画練習、約3.5分の最終動画、独立した代理利用者と再現の確認は残っています。

定型文修正と中立的な「Class project prototype」表記への変更後、既存テストと新しい回帰テストは11/27に
**322件通過、237.49秒、スキップなし**。これはソフトウェアのテスト数で、参照外出数ではありません。ローカルサーバーは修正を反映して再起動しました。

案内付きAI確認で、Alexは担当者の2経路の新しい不確実性表示と引用を確認。制限付きサーバーではParleyへ接続できず、
制限外の接続確認が成功した後、ネットワークを使えるサーバーへ再起動しました。その後の基準＋地域の実AI回答は、
松井田22/31を参照外出と区別して正しく示しましたが、計算していない割合の比較も追加しました。別の実AI比較の診断は
悪化する2件を正しく示しましたが、「唯一の便」という表現はデータに明示されていませんでした。3つの指示を明確にし、
統計の導出・裏付けのない唯一性の主張を禁止し、不明点を質問に絞りました。この指示だけの変更後、説明・評価の73テストが
4.63秒で通過。明確化した指示での担当者の実AI確認は、Alexが17:36:01.483ボストンに提示した回答で完了しました。確認コードやエンジンは緩めず変更していません。
モデルへの指示だけで意味全体を保証するものではありません。

明確化した指示で再起動後、Alexが17:28:23.107ボストンにtc-006の実AI住民説明を提示。行き・予約・帰りの時刻、
大人運賃、1日券、割引の注意は準備済みの結果と一致し、引用した全項目が存在しました。またresident-aで`/planner`を
直接開きForbiddenとなることを確認。このブラウザーの役割境界の証拠であり、全権限テストや代理利用者の試験ではありません。
表現上は、徒歩0分は本人の入力した前提であり、1日券の値段はGTFS運賃表ではなく結果に保持した市の公式案内が出典です。
割引の詳細と4つの不明点は、予約・運賃という主な質問に対して長めです。Alexが17:36:01.483ボストンに明確化後のP1/P2回答を提示。hc-001・tc-001の悪化、示した全時刻、松井田22/31が証拠と一致し、P1の19項目とP2の5項目の引用先がすべて存在します。裏付けのない唯一性や割合の比較は繰り返していません。P1は比較データに削除便の定義がないことを適切に不明とし、定義自体は出力ファイルにあります。これは渡すデータ・有用性の制限で、計算誤りではありません。3つの実AI経路と案内付き機能確認を検証しましたが、過去の採点は変更しません。

監査済みデータ版での最終確認の数値（11/27）：

- M1：未見5件は記録済み初回実行で凍結した期待値の全項目と一致。状態5/5、凍結した理由コード4/4。
  ax-001は意図的に状態だけを凍結し、失敗理由は実行前の説明に記載。この確認のために未見ケースは再実行していません。
- M2：開発用16件のうち判定不能は1件（6.25%）。残りは時刻表上成立8件、適切な往復なし7件。
- M3：準備した16/16の結果に出典・取得日・前提があり、表示用の部品にも含まれます。データと部品の確認であり、
  人によるブラウザーの通し確認とは別です。
- M4：2つのシナリオそれぞれで、凍結した人の期待ラベル6/6と一致。追加の開発用10件には人が凍結した
  シナリオラベルがないため、「16/16を手作業で確認」とは言いません。
- M5：往復が揃って運賃を計算した9件（予算超過のtc-004を含む）の片道18便で、不明運賃0/18。
  完全な運賃付き往復のない7件は分母から除外し、無料とは数えません。
- M7：別の学生による同じデータ版からの再現は未完了で、Takaが進行を担当します。AIによる確認は代わりになりません。

画面の確認：コード変更後にサーバーを再起動します。既存のアカウント設定はやり直しません。
住民は`/resident`、担当者は`/planner`・`/planner/scenarios`・`/planner/groups`を使います。
説明ボタンだけがAIを呼び、設定や追加パッケージがない場合は定型文が出ます。履歴を保存するチャットではありません。
現在の通常ストアの基準は開発用16件です（11/27 16:33ボストン作成、識別子は上の英語版）。以前の版は保存しています。
入力やデータを変えて基準を明示的に準備・再利用するときだけ、上の`prepare_demo.py`を実行します。
`heldout/`の5件は11/27の15:26（ボストン）にTakaが確認し、15:27の初回実行で凍結した期待値とすべて一致しました。
完了の記録は`heldout/manifest.json`と`heldout/first-run-20261127-1527.json`にあります。ケース本体は元のハッシュを保つため、
実行前のメタデータを残しています。この評価の証拠は開発用基準の準備とは分けて扱います。徒歩は与えた時間で、上限設定の機能はありません。
D-50は両者承認済みです。Takaは11/27、Alexは11/27 17:47:43.963ボストンに明示的に承認しました。教授の招待はAlexの指示で後回しにします。
独立したHTTP試験の16件ではs1が悪化2・不変13・未解決1、s2が改善1・不変14・未解決1となり、基準は変わりませんでした。

### 開発者向けのメモ（README から移した）

コマンドから1件を判定するには `scripts/check_outing.py outings/hc-001.json --romaji`、テストには `python -m pytest -q`
を、準備した環境の Python で実行します。既存の uv 環境では `uv sync` と `uv run` でも実行できます。

Windowsで多数の準備エラーが出て、最初の例外が`pytest-of-...`配下の`PermissionError`やアクセス拒否なら、
別のWindowsアカウント（開発用サンドボックスを含む）が一時フォルダを所有している可能性があります。
上の「Windows: pytest temporary-folder permissions」のPowerShell 2行を`Project`から実行し、
毎回新しい一時パスを作ってください。`--basetemp`は指定先が既存なら消去するため、プロジェクト・`data`・
Temp全体を指定してはいけません。一時保存先を新しくし、別アカウントが所有し得る`.pytest_cache`も避けるため、
その実行ではpytestの結果キャッシュを無効にします。すべてのテストは引き続き実行されます。アプリのサーバーは
別ターミナルで動かしたままにし、続く場合は件数だけでなく最初の例外を確認します。

#### AI の説明（任意、R8）

説明には MIT の Parley API を使います（MIT の大学院生は月ごとの無料クレジットあり。D-45）。使わなくても、結果と決まった理由の文は必ず出ます。使うときは、
https://parley.mit.edu/ の「Parley API」でキーを作り、リポジトリの直下の `.env`（Git に入らない。キーはコミットも共有もしない）に上の英語版の3行を書き、
`uv sync --extra ai` で追加分を入れてから、英語版のコマンドで動かします。
担当者向けには、シナリオのコマンドに `--explain` を付けると、変更が参照の外出にどう効くかを説明します（P1、D-46）。AI がなければ決まった要約を出します。

### 再現と出典

確認した GTFS は **2026/11/19 09:01:05 UTC（ボストン04:01:05）取得**、85,000バイト、
版は `2026/03/02改正-見える化ver2.6e` です。データは、自身の有効期間を **2026/5/15〜2027/3/31** と宣言しています
（安中市が発行者の `feed_info.txt` の feed_start_date と feed_end_date、`calendar.txt` も同じ日付）。
この日付はデータの中にしかありません。市の PDF の時刻表は「2026年6月1日現在」とだけ書き、終わりの日は書いていません。
3月31日は年度末です。したがって終わりの日は、データが扱う期間であって、時刻表が終わると告知された日ではありません。
エンジンは、この期間の外の日付を「バスがない日」ではなく「判断できない」として扱います。
完全な SHA256 は上の英語版に記載しています。取得した ZIP と取得記録は `data/raw/annaka/` にあります。
新規ダウンロードでは内容が変わることがあります。保存した版を再現するには `fetch_gtfs.py --from-disk` で
ハッシュを検証して再取り込みし、その後 `prepare_demo.py` を実行します。元の取得日時は維持されます。

参照テストは確認した版のハッシュを使います。データが変わった場合、答えを都合よく変えるのではなく出典を再確認します。
実データが必要なテストは、そのデータベースがなければスキップします。人の確認とテスト通過は別の証拠であり、
ソフトウェアのテスト数は手で確認した外出数ではありません。

## 授業の最終の目標

12/3 に向けて何を作るかは [build-brief.md](build-brief.md) の2節と4節、今何が動くかは上の[今の状態](#今の状態)
にあります。範囲は12/3 の線引き（build brief の台帳の D-16）で見直し中です。

**作る順番の区切り（D-37）。11/20 に前倒し：** 11/30 と 12/1〜2 に予定していたものは、すべて 11/27 の定例までに終える。
11/28〜12/2 は予備にする。

| いつまでに | 終えること | 誰が | 遅れたら |
|---|---|---|---|
| 11/22 | Tier 1 のエンジン：乗り換え（R3a、D-38）、予約の時刻（R2、D-41）、運賃（R3c）。遠丸団地のケースを手で確かめる | Taka | — |
| 11/23 | 住民の AI の最初の版（R8a〜R8c）。変更2通りの R6 のエンジン。R6 の画面の準備 | Taka、Alex | — |
| 11/24 | 参照の外出（15件、Alex の未見5件を含む）とシナリオを**固める**。Tier 1 がすべて動く | ふたり | Tier 1 が終わっていなければ、Tier 3 は「限界として示す」に戻す |
| 11/25 | Tier 2：担当者の AI が比較を説明、出力、10問の評価。未見のケースで確かめる | ふたり | 終わらないものは動画で「次の段階」とする |
| 11/26（Thanksgiving） | Tier 3：判定のまとめ（R9）、ケースの追加、担当者の質問、20問の評価。代理の利用者3人の予約 | ふたり | 同上 |
| 11/27 定例 | hc-003〜005 の人の確認。すべてを統合。別の人が README から再現。代理の利用者のテスト。動画の録画 | ふたり（動画は Alex） | — |
| 11/28〜12/2 | 予備：直しと撮り直しだけ。Taka は 12/2 が面接 | — | — |
| 12/3 | 提出（Alex） | Alex | — |

**日程：** 下の定例と時間は以前の配分です。定例の間の作業は上の区切りに従います。もう1人による確認は変わりません。

## 11/27 の定例の前と当日

11/25 に Taka が提案（経緯 17:37）。Alex のために作業する AI ツールは、ここから始めること。各単位の担当と状態は[今の状態](#今の状態)にある。

**Alex に 11/27 までにお願いすること**

1. **リポジトリのアクセス：** 最後にAlexが共有するか決めるまで招待しない（Alex、11/26 13:40:29.074）。
2. **未見の5件（D-21）：** エンジンを回す前に、市の PDF から各ケースの期待値を書く。もう一人の教授の4つの観点を含める：最終の帰り便、乗り換え、徒歩の上限、時刻表の有効期間の境目（たとえば最終日の 2027-03-31）。
3. **画面：** R6 の比較、R8 の説明（住民と担当者）、R9 のまとめ。書き出し（R15b）。
4. **build brief の記録表の D-44〜D-49 を読み、** 合意するか異論を出す。AI ツールは Alex の代わりに合意できない。
5. **README からの再現を Windows で試す。** 「別の人が README から再現」を満たすため。

**11/27 の定例（10:00〜12:00）でやること**

1. D-44〜D-49 の合意。
2. Alex の画面とエンジンをつなぐ。未見の5件を初めて回して照らす。
3. 代理の利用者のテスト。できなければ、予備の 11/28〜12/2 のどこでやるかを決める。
4. AI の説明は「分からない」が多いという Taka の見方を、動画と最終発表でどう扱うか。
5. もう一人の教授のフィードバックへの対応を確かめ、12/3 の提出物を点検する。

## 授業の最終（12/3）までの既存の定例（追加作業の配分が必要）

| いつ                                    | 2人でやること                                                                                                                                                                             | 要件                                                            | Taka の宿題                              | Alex の宿題                                                                |
| --------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | --------------------------------------------------------------- | ---------------------------------------- | -------------------------------------------------------------------------- |
| **11/13 15:30〜17:00**            | 1件を手で確認、判定結果の形、路線の読み込み、行きの判定                                                                                                                                   | R5（1件目）、R2（入力の形）、R4（形）、**R1**、R3（行き） | なし                                     | なし                                                                       |
| **11/18 16:00〜17:30**            | 本物のデータで1件を通しで動かし（行き・用事・帰り）、コマンドの出力で見せる。手で確認した結果との照合。動画の台本と、Code・Demo で映すもの。R3 の承認ポイントのうち中間に要るものを決める | R3（最初の版）、R5、R7                          | なし                                     | 中間の動画の録画と提出 1h                                                  |
| **11/19**                         | **授業の中間**：リポジトリのリンクと約4分の動画を提出（Alex が提出）                                                                                                                | R1、R4。R2・R3（最初の版）。R5・R7（一部）                      | —                                       | —                                                                         |
| **11/20、3h（開始時刻は要確認）** | 中間の指摘の反映、R3 の残りの承認ポイント、5件の照合、結果カード、テスト用の外出セット                                                                                                    | R5（5件の中間目標）、R4、R7                          | なし                                     | 画面の続き 3h                                                              |
| **11/27 10:00〜12:00**            | シナリオ比較、画面、ユーザーテストの準備                                                                                                                                                  | **R6**、R2（入力画面）、R4、R7                            | 修正 2h、ユーザーテストの協力 1h（任意） | ユーザーテスト 1.5h、README（install・run・中身の説明）1h、最終の動画 1.5h |
| **12/3**                          | **授業の最終**：提案の全範囲の実装、README つきのリポジトリ、約3.5分の動画を提出（Alex が提出）                                                                                     | R1〜R9 と上の横断的な確認項目                                    | —                                       | —                                                                         |
| **小計**                          | **8h**                                                                                                                                                                              |                                                                 | **3h**                             | **8h**                                                               |

要件の欄は、その回に扱う要件。**太字**は、その回で完了させる要件。

**R8**（根拠に基づく AI の説明と評価）と **R9** は12/3 の目標に含めます。この以前の定例表では、どちらも十分に時間を
割り当てていません。時間を足し、担当を決めます。R8 はもう授業版の任意の機能ではありません。
R6 は引き続きデモの中心です。変更によって助かる移動と困る移動の両方を示します。

## 授業の最終の後（概算）

| 段階                            | 2人でやること                                    | Taka の宿題                                         | Alex の宿題                  |
| ------------------------------- | ------------------------------------------------ | --------------------------------------------------- | ---------------------------- |
| **ODPT 版の範囲を決める** | 約3h：授業版を振り返り、作るものを決める         | なし                                                | なし                         |
| **ODPT 版を作る**         | 約6h：あんなカー、乗車記録、ログインなしの公開版 | 乗車記録の確認 2h                                   | なし                         |
| **仕上げと応募**          | 約6h：画面の仕上げ、動画の素材、最終確認         | 画面の磨き込み 2h、説明文とデータ一覧 2h、提出 0.5h | 動画と PDF 4h、最終確認 0.5h |
| **小計**                  | **約15h**                                  | **約6.5h**                                    | **約4.5h**             |

## 合計

|                | 定例  | 宿題    | 合計    |
| -------------- | ----- | ------- | ------- |
| **Taka** | 約23h | 約9.5h  | 約32.5h |
| **Alex** | 約23h | 約12.5h | 約35.5h |

**定例の進め方：** 最初の15分で、今日作るものと完了の条件を決めます。本編は1人が AI を操作し、もう1人が確認して、
途中で交代します。最後の15分で、動くものを確かめ、次の小さな作業を決めます。

**主な範囲：** Taka はデータ、エンジン、比較、修正、ODPT の機能追加と公開を持ちます。Alex は画面の土台、設計判断、
発表、資料を持ちます。

## 中間（11/19）

11/19 に提出済み（リポジトリのリンクと4分21秒の動画、Alex が提出）。見せたものは[今の状態](#今の状態)と
[midpoint-video.md](midpoint-video.md) にあります。

## 最終（12/3）に向けて

**提出するもの**（先生から）：

- 動いて、仕上がった実装
- GitHub リポジトリ：完全なソースと、install・run・中身の説明を書いた README
- 約3.5分の動画：問題、技術、コード、動く実演、大事なリスクや限界

**先生が言っていること：** 作るつもりのものではなく、実際に作ったものに絞り、最も良い成果を見せる。動画は簡潔にし、
映像制作の質より分かりやすさと中身を優先する。必要以上に複雑にせず、野心的で未完成なものより、よくできたものを目指す。
意味のあるものを作り、動くことを実演し、設計の判断を説明する（材料は `docs/units/` の Decision log）。

**動画テンプレート：** 先生の[テンプレートフォルダー](https://drive.google.com/drive/folders/1yDLCaEDst3Ea3OC3vXn0kaRalhwCXSeP?usp=share_link)
にある構成と時間配分の提案を手引きにする。提出要領とリンクは11/27にAlexが再共有したもので、合意済みの機能範囲を変えたり、
未完了の確認を完了扱いにしたりするものではない。

**完了の条件：** README を書いた人以外が、まっさらなリポジトリの写しで、README の install と run の手順をたどれる。

## まだ確認が要ること

- **授業の最終と ODPT までの作業計画（会議の議題）：** まず、作業に何時間要るか、どう分担するか、どう意思決定するかを決める。
  具体的な日付はそのあと：定例の開始時刻（18時までに終える）、12/25 と 1/1、作業枠を足すか ODPT の範囲を絞るか、ODPT を
  誰が提出するか。Taka は 12/2（昇格試験の面接）、12/19〜25（旅行）、1/8〜10（ワシントンの会議）は作業できないので、ODPT は
  1/7 までに仕上げる。締切は 1/11 09:59（ボストン時間）。Alex は 12/14〜21（カナダ）は不在、12/23〜1/15 はシンガポールから
  リモートで作業する（ボストンより13時間進んでいる）。Thomas は今学期は忙しい。
- **教授がリポジトリを見られるようにする：** もう一人の教授はリポジトリを開けなかった（非公開のため）。持ち主の Alex が、12/3 までに招待するか、どう共有するかを決める。非公開のリポジトリも、招待した人は clone できる。選べるのは、このリポジトリに招待するか、提出用のきれいな写しを公開するか（「公開」を参照）。
- **Task 3、README からの再現（M7）：** 11/27 に Taka が自分の作業フォルダで README の macOS の手順を実行し、動いた。M7 は
  チーム外の人が新しい clone で行うことなので、定義のままでは満たさない。チーム外の人に頼むか、チームメンバーによる手での再現として
  数えるか（build brief の M7 を変えるので、両者の承認が要る）を決める。
- **12/3 の後の担当者の画面（ODPT。授業の最終では直さない）：** 画面を試した Taka のメモ（[画面の単位の経緯](units/midpoint-workspaces.md#経緯)、
  11/27 23:21）：基準の地図を見やすくし、出発地のアイコンをなくす。シナリオの結果を小さな件数の行ではなく割合やグラフで示し、
  各変更の意図を書く。担当者が変更を作れるようにする。グループの画面の目的をはっきりさせ、「エリア」が出発地の地区だと示す。
  Claude Code の提案（11/28）：基準とグループを地図ひとつの担当者の画面にまとめ、手で確かめた外出と架空の外出ははっきり分ける。
  時刻表の変更を16件だけでなく架空の120件にも当てる。傾向を AI がまとめて考えられる変更を示し、人口統計や流動統計を加える。
  どれも未決。
- **未見の証拠（D-21）：** 最終の帰り便、乗り換え、入力した徒歩、有効期間の境目を説明するときは、凍結したケースと初回の実行記録を使う。現在の完了状況と範囲は[今の状態](#今の状態)を参照する。
- **公開：** リポジトリの公開が必要なら、このリポジトリではなくきれいな写しを公開する（消したファイルも git の履歴に残るため）。

## 経緯

新しい順。過去の項目は書き換えない。

### 2026-11-28 00:04 — デモを試して出た議題（Taka）

- **問い：** 担当者の画面の改善案と、アクセスと Task 3 の未決の点を、今後の議題に入れるよう Taka が求めた。
- **記録：** 「まだ確認が要ること」に3項目：リポジトリのアクセスの選択肢、Task 3（M7）の数え方、12/3 の後の担当者の画面の案。
  何も決めていない。決まるまで台帳の行はない。
- **本文の変更：** 両言語の「まだ確認が要ること」。

### 2026-11-27 17:51:12.566 — リハーサル後の授業最終提出までの作業

- **問い：** D-50と修正した定型文を承認したAlexが、残る作業を尋ねた。
- **確認：** 現状の正本はREADME。この計画には最終有効日のケースがないという古い確認事項が残っていたが、
  ax-004の凍結した入力は2027-03-31を扱っている。
- **表現の変更：** 古い確認事項を凍結した証拠とREADMEへの参照に置き換え、日付つきの履歴は保存。
  ケース・機能・承認要件や新たな範囲の判断は追加しない。

### 2026-11-27 14:28:14.623 — Alexが最終提出要領を再共有

- **問い：** ローカルの作業を公開する前に、先生の最終課題の提出要領を記録する。
- **記録：** 動いて仕上がった実装、完全なソースと導入・実行・プロジェクトの説明を含むREADMEを備えたGitHubリポジトリ、
  約3.5分の動画。動画は完成した成果のうち、問題・技術・コード・動く実演・重要なリスクや限界を示す。共有されたテンプレートを
  手引きにし、映像制作の質より分かりやすさと中身を優先し、不要な複雑さを避けて設計の判断を説明する。
- **本文の変更：** 「最終に向けて」の注意点を補い、テンプレートフォルダーへのリンクを追加。範囲変更や検証の承認はない。

### 2026-11-25 17:37 — 11/27 までに Alex がやることと定例の議題（Taka）

- **問い：** Alex が 11/27 の定例までにやることと、定例でやることをどこに記録すれば、pull したあと Alex の AI ツールが見つけられるか（Taka、17:35）。
- **考えたこと：** プロンプトのログ（規則で一覧は書かない）、README の新しい節（状態だけを書く）、この計画。
- **決めたこと：** この計画に「11/27 の定例の前と当日」の節を置く。Claude Code が下書きし、Taka が承認した（17:37、「それで書いてプッシュして」）。Alex はこの一覧にまだ合意していない。
- **本文の変更：** 新しい節。

### 2026-11-25 17:21 — 中間発表へのもう一人の教授のフィードバック（Claude Code が記録、Taka の依頼）

- **問い：** もう一人の教授のフィードバック（11/22 に Alex が共有。中間発表の動画の書き起こしにもとづく）は何を求めていて、今の作業はどこまで応えているか。
- **フィードバックの要点：** 外出全体（行き・用事・帰り）を見る焦点と、「行けない」と「判断できない」の区別はよい。住民の記録と担当者の固定した基準を分けている点もよい。参照の外出すべての人の確認を終え、最終の帰り便・乗り換え・徒歩の上限・時刻表の有効期間の境目を含む未見のケースを足すこと。シナリオの比較では外出の条件を固定し、改善と悪化の両方を示し、テストの外出を実際の需要の主張と分けること。機能を広げる前に主な判定と再現できる準備を優先すること。AI の各文をエンジンの結果にたどれるようにすること。リポジトリは開けなかった。
- **今の状態と照らして（11/25）：** 16件すべて人が確認した（tc-005〜tc-011 は抜き取り）。R6 は同じ外出で前後を比べ、改善と悪化を数えている。外出と R9 の判定は架空と明示している。AI の答えはデータと照らしている（D-45、D-47）。残り：未見のケース（Alex）、リポジトリのアクセス（非公開。Alex）、別の人による README からの再現。
- **決めたこと：** なし。残る2点を「まだ確認が要ること」に足し、hc-003〜005 の点は消した（11/25 に済み）。
- **本文の変更：** 「まだ確認が要ること」。

### 2026-11-24 12:55 — 予約の時刻を Tier 1 へ（D-41）

- **決めたこと：** 予約の時刻は R3a と一緒に作る（build brief D-41。Taka と Alex）。
- **本文の変更：** 11/22 の区切りに予約の時刻を足し、11/25 の区切りから外した。

### 2026-11-20 18:10 — 区切りを 11/27 までに前倒し（Taka）

- **決めたこと：** 11/30 と 12/1〜2 に予定していたものを 11/27 の定例までに終える。固めは 11/25 から 11/24 へ。11/28〜12/2 は予備。
- **本文の変更：** 区切りの表（担当を足した）と日程の段落。17:35 の項目の日付を置き換える。

### 2026-11-20 17:50 — 動画は決定。hc-003〜005 は 11/27 の定例で

- **決めたこと：** 動画は git に残し、12/3 の動画は当面コミットしない（build brief の D-18）。hc-003〜005 は 11/27 の定例で確かめる（D-21）。
- **本文の変更：** 「まだ確認が要ること」から動画の項目を外し、hc-003〜005 の項目を直した。

### 2026-11-20 17:35 — 作る順番の区切り（D-37）

- **決めたこと：** 12/3 までに Tier 1〜3 を順に（build brief の D-37）。区切りは 11/24、25、27、30 と 12/1〜3。
- **本文の変更：** 「授業の最終の目標」に区切りの表を足した。

### 2026-11-20 17:09 — 計画を日程・担当・時間だけにした（D-35）

- **問い：** 改訂した build brief を採ったので、範囲と状態をどこに置くか。
- **決めたこと：** 範囲と12/3 の目標の一覧は build-brief.md の2節と4節へ。状態と中間で見せたものは README.md に。このファイルは
  日程・担当・時間・「まだ確認が要ること」だけを持つ（D-35、Taka と Alex）。
- **本文の変更：** 「現在の授業最終の目標」を「授業の最終の目標」（参照先と日程の段落）に、「中間（11/19）に向けて」を短い
  「中間（11/19）」にした。古い本文は git の履歴にある。

### 2026-11-19 14:16 — 「まだ確認が要ること」を今に合わせた（Taka）

- **問い：** 「まだ確認が要ること」のうち何が残っているか。今日わかったことから何を足すか
- **決めたこと：** 11/19 の提出、動画テンプレートのリンク、先生へのリポジトリの共有は済んだので消した。定例の開始時刻、
  12/25・1/1、ODPT の時間の問題は1つの議題にまとめる。先に時間・分担・意思決定の方法を決め、日付はそのあと。Taka の作業できない
  日を記録し、ODPT は 1/7 までに仕上げる。git の動画は議題にする。hc-003〜005 は最後に人が確かめる（どちらでもよい）。
  きれいな写しの公開はそのまま。時刻表の版の表記は確かめた（[照合記録の経緯](units/midpoint-reference-checks.md#経緯)）
- **未決：** ODPT の「作る」段階にある「乗車記録」が何を指すか
- **本文の変更：** 「まだ確認が要ること」

### 2026-11-19 08:01:21.652 — 中間の実装と動画をmainへpush（Alexが指示）

- **問い：** 現在の変更をGitHubにpushし、動画もリポジトリに含める。
- **検討：** 共同作業中の`main`、フォルダ内の4分21秒のMP4、リスクのスライド、145件通過のテスト結果と、認証情報・DB・取得データを除外すること。
- **決定：** 中間の実装・テスト・文書・MP4・リスクのスライドを`main`にまとめてコミットし、push前にfetchして共同作業者の変更を保つ。アプリはローカルデモのままで、リポジトリの公開範囲は変更しない。
- **本文変更：** ローカルのみという以前の制限を今回の指示に更新し、この計画とREADMEから動画・スライドへリンク。

### 2026-11-19 03:57:50.209 — 元の中間の流れを前倒し（Alex が指示）

- **問い：** 録画前に提案のエンジン・両画面・役割チェック・基準地図を実装するか。
- **検討：** 後のコマンドだけの計画には元の中間の約束が欠けていた。既存の直通エンジンは再利用できる。
- **決定：** 今ローカルで実装し、入力・出典を固定、5件の照合状況を正確に記録する。12/3 の全体目標と古い経緯は維持。
- **本文変更：** 中間の録画項目を更新し、[画面の契約と検証](units/midpoint-workspaces.md)・[照合記録](units/midpoint-reference-checks.md)を追加。`main` のローカルだけで、コミット・push はしない。

### 2026-11-19 03:40:58.919 — 担当者のデモ用の架空の入力（提案、実装は未承認）

- **問い：** 03:33:14.190 に Alex は、架空の住民の申し込みで担当者向けの集計を更新し、助かる外出と困る外出を比較できる
  流れを確認した。03:40:58.919 には12/3 のデモに「架空の入力」を使う案を出した。時刻はこの Codex セッション記録から
  取得したボストン時間。
- **考えたこと：** 手で確認する検証用の集合は固定し、別の再現可能な架空のデモ用外出を追加して判定・集計する。同じデモ用
  外出を基準の時刻表と仮の変更後の時刻表で比べる。集計の件数だけでは日付・バス停・条件が足りないため、エンジンに渡す
  架空の入力はデモ用の固定データとして用意する案。住民の非公開の旅程を担当者に見せるものではない。集計は事前に定めた
  テスト用の外出の結果と分け、数は人数や実際の需要ではなく判定の回数とする。
- **決定・未決：** 意図する担当者の流れの説明は03:37:20.952 に了承された。架空の入力の仕組みはまだ提案であり、具体的な
  データ、申し込み・更新のきっかけ、実装は未承認・未実装。R9 の集計表示と R6 の比較を支える案で、更新がすでに自動で
  動くと主張しない。実際のバス運行の変更はアプリの外。
- **本文の変更：** この案についてはなし。プロンプトログの追記に合わせて議論を記録した。

### 2026-11-19 — 提案の授業版の全範囲を12/3 の目標とする（Alex が決定）

- **問い：** 11/18 16:50 の項目にある範囲の縮小は、まだ現在の方針なのか。
- **考えたこと：** 元の提案文書5つ、11/18 に追加実装した機能、後で決めた R9。
- **決めたこと：** Alex は、デモ・発表・動画に向け、提案の授業最終の全範囲を12/3 までに実現する目標を確認した。
  授業と ODPT の境界は保つ。アカウント、担当者の地図、AI 評価は最終に向けた作業であり、省略可能な項目ではない。
  担当・順序・追加時間は今後割り当てる。新たな空き時間を勝手に仮定していない。作業上の20〜30件の目標は広い方の文書に
  合わせたもので、10〜15件と20〜30件の差は上に残した。
- **本文の変更：** 現在の目標と確認項目を追加。最終の要件、R8・R9 の配分の記述を更新。以前の定例予算と中間の一覧を
  その後の進捗から区別した。build-brief も合わせた。コードと元の提案ファイルは変更していない。

### 2026-11-19 02:52:25.601 — 元の11/19 中間目標に対する進捗（確認）

- **問い：** 現在の実装は11/18 より前の計画と比べてどこまで進んでいるか。
- **確認したこと：** ローカルのコード、テスト、外出ファイル、その後の経緯。以前の範囲では、R1 と R4 は選定したサービス
  向けに実装済み。R2・R3 は直通の便、入力された徒歩時間、コマンド出力、最小限の住民・担当者ページを持つ最初の版。
  R5 は記録して手で確認した外出2件と徒歩の派生ケースで、5件の目標と未見の集合は未完成。R7 は前提とフィード・版の識別子を
  出すが、取得日・有効期間をすべての結果に明示していない。R6 と R9 は未実装。R8 は定型文の説明だけで AI の統合・評価は
  ない。後の全提案の決定で最終の目標は広がったが、この確認はその拡張後の要件が完了したという主張ではない。
- **検証の限界：** R3 の経緯には11/18 に51件のテスト通過とあるが、この確認で Codex は再実行していない。ローカルの
  コピーにはダウンロード済みの時刻表データベースがなかった。
- **決定・本文の変更：** 確認時には範囲の決定も編集もしていない。今回 Alex がこのセッションのプロンプトの追記を依頼したため、
  後から記録した。時刻は元のプロンプトのボストン時間。

### 2026-11-18 17:36 — 授業の最終に R9 を追加（決定）

- 12/3 までに、担当者は架空の住民の申し込みのまとめも見られるようにする。詳しい決まりは [build-brief の経緯](build-brief.md#decision-log)。
  日程はまだ。時間の問い（16:50）に加わる
- **本文の変更：** まだなし（日程は後で）

### 2026-11-18 17:26 — 授業のデモ用に、ローマ字のバス停名を切り替えで出す（決定）

- **問い：** 授業の聞き手は英語を読むが、あんバスのデータに英語のバス停名はない。英語で出せるか
- **分かったこと：** データの `translations.txt` の英語は、事業者名と行き先の表示3つだけ。ただし乗り場すべてに公式のひらがなの読み
  （ja-Hrkt）がある。読みに単語の区切りはない
- **考えたこと：** A、公式の読みをコードでローマ字にする（データから作るが、翻訳ではなく読み。長い名前は1語になる：
  "Beishiamōruiriguchi"）。B、Demo のバス停だけ自分たちで英語名を付ける。C、画面は日本語でナレーションで英語
- **決めたこと：** A を切り替えにする。`scripts/check_outing.py` と `scripts/serve.py` に `--romaji` を付けると
  「Minorigaoka 3 bangai (みのりが丘３番街)」と出す。何も付けなければ出さない。ODPT 版はこちら（日本語だけ）。中間と最終の動画では
  付ける。取り込みで `translations.txt` も読むようにし、すでにある zip から取り込み直したので取得日は変わらない。表示だけの変更で、
  結果の JSON とエンジンは変えていない
- **本文の変更：** なし（README の Run）

### 2026-11-18 17:14 — 中間は、プラン A と最小限の Web ページ（決定）。担当者が住民の検索の記録を見ること（選択肢、後で）

- **問い1：** 定例の残り1時間で、提案が中間に約束したものの一部を見せられるか（16:43 の項目）
- **決めたこと1：** プラン A に、最小限の Web ページを足す。住民のフォーム（バス停を一覧から選ぶ → 結果カード）と、担当者の表（`outings/`
  の外出をすべて同じエンジンに流す）。Python の標準機能（`wsgiref`）だけで、`uv run python scripts/serve.py` で動かす。テスト3件、全体で
  24件通過。ログイン・役割・地図は作っていない。どのページにもそう書いてある。担当者はテスト用の外出と取り込んだ時刻表だけを使い、ページを
  開くたびに計算する（提案では前もってまとめて計算する）
- **問い2：** 担当者は、個人情報なしに住民の検索を見られないか。やらないと決めたのか
- **分かったこと2：** やらないと決めたことはない。提案では任意の機能。理由は、担当者の画面は住民なしで使える必要があること、名前を消す
  だけでは匿名にならないこと（粗いまとまり、少人数のまとまりは出さない、同意）、検索の数は人の数ではなく、この方針は需要の測定をしない
  こと
- **考えたこと2：** 授業版は架空の申し込みで見せる（粗い地域、時間帯、行き先の種類）。数は「検索」と書く。公開する ODPT 版は、本物を
  集める前に個人情報の設計をする
- **決めたこと2：** 今はやらない。中間の後の選択肢として、範囲の問い（16:50 の項目）と一緒に考える
- **本文の変更：** なし

### 2026-11-18 16:50 — 提案の範囲が、残りの時間に収まらない（未決、後で考える）

- **問い：** 中間を A にしても、12/3 までに 1.125 の提案の中身を全部仕上げられるか
- **分かったこと（大まかな見積もり）：** 提案の残りの作業は約27〜40時間。乗り換えと徒歩 4〜6時間、運賃と予算の上限 1〜2時間（あんバスは
  一律300円だが、運賃の表は取り込んでいない）、住民の画面 2〜3時間、担当者の一覧 2〜3時間と地図 +2時間、アカウントと役割のチェックと
  そのテスト 4〜6時間、AI の説明と20問の評価 4〜6時間、時刻表の変更2〜3通りと比較 3〜4時間、手で確かめるケース10〜15件 3〜5時間、
  ユーザーテストと再現できる README 2〜3時間、データ更新の実演と架空の外出の保存 1〜2時間。この計画の残りは約16人時（定例5時間×2人、
  宿題 Taka 3時間・Alex 8時間）
- **考えたこと：** (1) 時間を足す。(2) 範囲を絞り、動画と README で理由を言う（残す：住民の画面と結果カード、ケース10〜15件、時刻表の
  変更の比較、簡単な AI の説明。小さくする：乗り換え1回、徒歩は固定の分数、担当者は一覧だけで地図なし。先に方針を決める：提案で中核の
  アカウントと役割のチェック）。(3) 両方。宿題で個別に作業すれば差は埋められる（2週間で1人あたり約6〜12時間増）。条件は、時間をこの
  計画に書くこと、範囲で分けること（Taka：データ・エンジン・比較、Alex：画面・設計・発表。AI とアカウントは担当を決める）、どの単位も
  もう1人が確認すること（作業ごとにブランチ）、画面とエンジンを並行して作れるよう結果の形を先に固めること
- **決めたこと：** まだなし。提案は Alex の提出物なので、何を残し何を変えるかは Alex が決める
- **本文の変更：** まだなし

### 2026-11-18 16:43 — 中間で、提案が約束したものを見せられるか（未決）

- **問い：** 1.125 の提案は、中間で、動くエンジン、2つの画面（住民と担当者）、役割のチェック、基準の地図を見せると約束している
  （[build-brief の経緯](build-brief.md#decision-log) の差1）。今日作れるか。動画の提出は 11/19 で、Alex は今夜録画する
- **分かったこと：**

  | 中身 | 今 | 今日できるか | 目安 |
  |---|---|---|---|
  | 動くエンジン | できている（直通の便、徒歩なし）。本物のデータでコマンドから動く | ― | ― |
  | 住民の画面（フォーム → 計算 → 結果） | ない | 最小限の1ページなら今夜できる | 約2時間（案の承認・テスト込み） |
  | 担当者の画面（まとめて判定 → 一覧） | ない | 一覧表だけなら可能。ただし判定する外出が2件しかない | 約1〜2時間 |
  | 基準の地図 | ない | 今日は厳しい。バス停の座標は167か所すべてあるが、地図の表示と色分けに時間がかかる | 2時間以上 |
  | 役割のチェック（ログインと権限） | ない。ログインを入れるかも未決 | 今日はやるべきでない。見た目だけのログインは、提案が言うサーバー側の権限のチェックとは別物で、見せると誤解を招く | 数時間。先に方針を決める |

- **選択肢：**
  - **A（推奨）：** 正直に途中を見せる。Demo は本物のデータでのコマンド（2件）。画面は2つの画面のワイヤーフレームを、次に作るものの
    設計とはっきり示して見せる。動いているようには見せない。Next steps と Risks で、提案から変えたことを1〜2文で言う（例：中間では
    エンジンの正しさを先に固めた。画面と権限は最終までに作る）。先生の「実際に作ったものに絞る」「途中段階の試作でよい」に合う
  - **B：** A に加えて、住民の画面を最小限だけ今夜作る。約2時間で、Alex の録画より前に終える必要がある。ぎりぎりで、急ぐと案の承認と
    テストを飛ばしやすい
  - **C：** 地図や役割のチェックまで作る。今日は現実的でない
- **決めたこと：** まだなし。Alex と決める
- **本文の変更：** まだなし

### 2026-11-17 — 授業の提出物が確定（決定）

- **問い：** 先生から中間と最終の提出物が届いた（Alex 経由）。計画の何が変わるか
- **考えたこと：** 先生の原文、R3 がすでにできていること（最初の版で帰りまで判定できる）、非公開のリポジトリ、中間の動画に
  R3 の承認ポイントのどれが要るか
- **決めたこと：** 日付は 11/19 と 12/3。11/18 は1件を通しで動かし、動画の計画を立てる。中間に要らない R3 の承認
  ポイントは 11/20 に回す。動画の録画と提出は Alex。README は install・run・中身の説明を含める。まだ決まっていないのは、
  提出の時刻、テンプレートのリンク、リポジトリの見せ方
- **本文の変更：** 冒頭と表の日付、11/18・11/19・11/20・11/27・12/3 の行（11/19 は、一部しかできていない要件を分けて書く）、
  要件の欄の凡例、中間の節、最終の節（新規）、まだ確認が要ること
