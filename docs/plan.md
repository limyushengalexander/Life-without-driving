# Plan

When we build what, and who does what. What we build is in [build-brief.md](build-brief.md). This plan changes as
we go. Hours are estimates. English first, Japanese below. If the two differ, fix both.

The overall order is: class midpoint (Nov 19), class final (Dec 3), ODPT submission (Jan 11, 09:59 Boston time).
We do most of the work together in the meetings. Meetings end by 18:00. Dec 11 is off.

## Current class-final target (confirmed Nov 19)

Alex confirmed that we are working towards the **full class-final scope in the five proposal documents by
Dec 3**, for the demo, final presentation and video: `proposal.pdf`, `proposal.pptx`,
`Life_Without_Driving_Flows.pptx`, `P2 - Solution Flow.docx`, and `P2 - Solution Flow Q&A.docx`.
The Nov 18 16:50 discussion below remains a historical record. Reducing the proposal scope is no longer the
current direction. Allocating enough work time and assigning the remaining tasks still need to be done.

The target is the class scope in those documents, plus the later R9 decision. Features explicitly left for ODPT
or marked optional in the originals do not all become class requirements. In particular, on-demand integration
remains a class stretch goal; bookings and actual service approval stay outside the app.

| Work to finish | Requirements / final evidence |
|---|---|
| Selected An-bus services, official rules, source dates and versions; a clearly labelled test data refresh | R1, R7. Recompute the baseline after the update and retain references to the previous version. |
| Resident form, validation and confirmation; activity windows or fixed appointments, duration, return deadline, walking, transfers and budget | R2, R3. Selected origins and 3–5 destinations; checked walking connections and at most one transfer each way. Preserve appointment timing. Known fares are calculated; missing fares remain unknown. |
| Result cards with reasons, journey details, assumptions and data dates; revising a request reruns the engine | R4, R7. Code supplies the result, even when AI is unavailable. |
| Documented reference outings and a stored, versioned planner baseline computed in a batch | R5. Working target: 20–30 hand-checked cases, including a held-out subset. Five cases are an intermediate milestone. |
| Planner map, filters, sortable results, failure/unknown summaries and evidence/report export | R4–R7. The planner works from the test outings without depending on resident submissions. |
| 2–3 predefined timetable scenarios, applied to copies of the baseline | R6. Keep outing conditions fixed; shift affected stop times consistently; compare improved, worsened, unchanged and unresolved outcomes reproducibly. |
| Grounded AI explanation and limited follow-up questions, with citations or explicit uncertainty | R8. 20 evaluation prompts with zero invented travel-critical facts in that test set; the basic result and explanation survive AI failure. |
| Coarsely grouped fictional resident checks, kept separate from the test-outing results | R9. Withhold or merge small groups; label counts as checks, not residents or demand. |
| Fictional resident/planner accounts and private saved fictional outings | Across the workspaces. Enforce permissions on the server; UI, API and AI-tool tests must block other users' private data and unauthorized scenario changes. |
| Usability and a repeatable final demonstration | Three proxy testers complete the core tasks; another student can run the documented demo from the same data snapshot. Finish the README, final video and stated limitations. |

**Source difference:** `proposal.pptx` says 10–15 hand-checked cases; `proposal.pdf`, the flow deck and the Word
documents say 20–30. Use 20–30 as the working planning target to cover the fuller commitment; this is an explicit
reconciliation of the sources, not a claim that they agree. These are outing cases, not the software test count.

Interpret timetable and appointment times in Japan local time. Show the service coverage with results: a failed
fixed-route check excludes unassessed Anna-car options and does not establish that no car-free outing is possible.

**Scheduling:** the meeting table and hours below are the earlier allocation, not a sufficient revised budget for
this full target. Re-estimate the remaining work after the Nov 18 additions, assign owners and individual work
between meetings, and arrange review by the other person. Keep the proposal's Nov 25 case/scenario freeze and AI
checks as the next target; use the remaining time before Dec 3 for integration, held-out checks, proxy testing,
reproducibility and recording. Detailed assignments and added hours are still open; the scope target is decided.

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

## Ready for the midpoint (Nov 19)

**What to submit** (from the professor): a link to the GitHub repository, and a video of about 4 minutes. Slides,
screen recordings, a live demonstration or a mix are all fine. Alex records and submits it.

| Part         | Time  | What it covers                                 |
| ------------ | ----- | ---------------------------------------------- |
| Introduction | 10 s  | The team and the project                       |
| Pitch        | 30 s  | The problem and why it matters                 |
| Technology   | 30 s  | Technologies, models and tools                 |
| Code         | 1 min | The most important parts of the implementation |
| Demo         | 1 min | What works now. A partial prototype is fine    |
| Risks        | 30 s  | Challenges and uncertainties that remain       |
| Next steps   | 30 s  | What we will finish before the final           |

The professor does not expect a finished product. They want to see meaningful implementation progress, evidence
that the technical approach works, and a credible path to completion.

**What we show (updated Nov 19 before recording):**

- Audited four-route An-bus snapshot and a frozen midpoint input contract; see the [workspace unit](units/midpoint-workspaces.md).
- Resident login → validated form → confirmation → whole-outing calculation → result with assumptions and source dates → private save.
- Planner login → stored, versioned five-case baseline → outcome counts, status filter, geographic map and case table.
- Server-enforced role checks and saved-record ownership, including API tests; the same engine serves both workspaces.
- Five documented reference outings spanning success, failure and unknown: two human-checked; three independently source-checked by Codex and **awaiting Alex/Taka confirmation**. See the [audit](units/midpoint-reference-checks.md).

The midpoint slice uses direct buses, one destination and supplied walking durations. It does not complete the
full R2/R3 or R5 requirements. R1/R4 are demonstrated for the selected services; R7 now shows provenance and
assumptions in the result. R5 has a stored five-case baseline, with additional human review and held-out cases
still needed. Account and map foundations are present; the final interaction/evidence work remains.

**Still ahead:** independent human confirmation of the three new cases; checked walking connections, one
transfer, appointment windows and fares/budget; 20–30 cases with a held-out subset; timetable scenarios (R6),
grounded AI and its evaluation (R8), fictional grouped checks (R9), richer planner controls/export, proxy tests
and reproduction by another student. The full Dec 3 target above remains unchanged.

**Recording:** follow [midpoint-video.md](midpoint-video.md). This replaces the earlier command-only midpoint
plan. The five-case baseline is separate from private resident history and does not update on a resident save.
On November 19 Alex authorized committing and pushing the current changes and recorded video to this
repository's `main` branch. The [recorded midpoint video](<../1.125 Midpoint Video.mp4>) is 4:21 long;
the [risks slide](<../Midpoint risks and limitations.pptx>) accompanies it. The app still runs locally.

**Repository access:** the repository is private. Before submitting, decide how the professor can see it.

## Ready for the final (Dec 3)

**What to submit** (from the professor):

- A working, polished implementation
- The GitHub repository: complete source code and a README explaining how to install, run and understand the
  project
- A video of about 3.5 minutes: the problem, the technology, the code, a working demonstration, and important
  risks or limitations

**What the professor asks us to keep in mind:** focus on what we have actually built, not what we intend to build.
A well-executed project is better than an ambitious but incomplete one. Explain our engineering decisions: the
decision logs in `docs/units/` are the source for this.

**Done when:** someone other than the person who wrote the README can follow its install and run steps on a fresh
copy of the repository.

## Still to confirm

- **Work plan to the class final and ODPT (a meeting topic):** first decide how many hours the work needs, how we
  divide it, and how we make decisions. Only then set dates: meeting start times (meetings end by 18:00), Dec 25
  and Jan 1, extra work sessions or a narrower ODPT scope, and who submits ODPT. Taka cannot work on Dec 2
  (promotion interview), Dec 19–25 (travel) or Jan 8–10 (conference in Washington), so the ODPT entry should be
  finished by Jan 7; the deadline is Jan 11, 09:59 Boston time. Alex is away Dec 14–21 (Canada) and works remotely
  from Singapore Dec 23–Jan 15 (13 hours ahead of Boston). Thomas is busy this term.
- **The 68 MB midpoint video in git (a meeting topic):** keep it, or move it out (removing it from the history
  needs a rewrite both of us agree to).
- **Human check of hc-003–005:** at the end; either of us can do it.
- **Publishing:** if the repository has to be public, publish a clean copy rather than this one, because removed
  files stay in the git history.

## Decision log

Newest first. Old entries are not rewritten.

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

## 現在の授業最終の目標（11/19 に確認）

Alex は、**5つの提案文書にある授業最終の範囲を、12/3 のデモ・最終発表・動画までに実現する**方針を確認しました。
対象は `proposal.pdf`、`proposal.pptx`、`Life_Without_Driving_Flows.pptx`、`P2 - Solution Flow.docx`、
`P2 - Solution Flow Q&A.docx` です。下の11/18 16:50 の議論は過去の記録として残します。提案の範囲を縮めることは、
現在の方針ではありません。必要な作業時間の確保と、残る作業の担当決めは引き続き必要です。

目標は、文書の授業版の範囲と、後で決めた R9 です。もともと ODPT 向け、または任意とされた機能をすべて授業の必須には
しません。特にオンデマンドの統合は授業では余裕があればの機能で、予約や実際の運行変更の承認はアプリの外です。

| 仕上げる作業 | 要件・最終で示す証拠 |
|---|---|
| 選定したあんバスの路線、公式の規則、出典の日付と版。テストと明記したデータ更新 | R1、R7。更新後に基準を再計算し、以前の版への参照も残す。 |
| 住民の入力・検証・確認。到着時間帯または固定の予約時刻、滞在時間、帰宅期限、徒歩、乗り換え、予算 | R2、R3。選定した出発地と3〜5か所の目的地。確認済みの徒歩接続と片道1回までの乗り換え。予約時刻を守り、分かる運賃は計算し、不明な運賃は不明のままにする。 |
| 理由、経路、前提、データの日付を示す結果カード。条件を直したら再計算 | R4、R7。AI が使えなくてもコードの結果を出す。 |
| 記録された参照用の外出と、バッチ計算して保存・版管理した担当者用の基準 | R5。作業上の目標は、未見の一部を含む手で確認した20〜30件。5件は途中の目標。 |
| 担当者の地図、絞り込み、並べ替え可能な結果、失敗・不明の集計、根拠やレポートの出力 | R4〜R7。担当者は住民の申し込みに頼らずテスト用の外出で使える。 |
| 基準のコピーに適用する、事前に決めた2〜3通りの時刻表変更 | R6。外出の条件は固定。影響する停留所の時刻を整合させ、改善・悪化・変化なし・未解決を再現可能な形で比べる。 |
| 根拠に基づく AI の説明と限定した追加質問。引用または不明の明示 | R8。評価用20問で移動に重要な事実の捏造が0件。AI が失敗しても基本の結果と説明が出る。 |
| テスト用の外出とは分けた、架空の住民の判定の粗い集計 | R9。少人数のまとまりは出さないか合わせ、数は住民数や需要ではなく判定の回数と書く。 |
| 架空の住民・担当者アカウントと、自分だけが見られる架空の保存済み外出 | 両画面にまたがる要件。サーバーで権限を守り、UI・API・AI ツールのテストで、他人の非公開データや無権限のシナリオ変更を防ぐ。 |
| 使いやすさと、再現可能な最終デモ | 代理の利用者3人が主要な操作を完了。別の学生が同じデータの写しから手順通りに動かせる。README、最終動画、限界の説明を仕上げる。 |

**文書間の差：** `proposal.pptx` は手で確認するケースを10〜15件、`proposal.pdf`・フローのスライド・Word 文書は
20〜30件としています。広い方の約束を満たすため、作業上の目標は20〜30件とします。文書の差を明示して整理したもので、
全部が一致しているという意味ではありません。これは外出の件数であり、ソフトウェアのテスト件数ではありません。

時刻表と予約の時刻は日本の現地時刻として扱います。結果には対象の交通サービスを示します。固定路線で成り立たなくても、
未評価のあんなカーは含まれないため、車なしでは外出できないと断定するものではありません。

**日程：** 下の定例と時間は以前の配分で、この全範囲に十分な改訂予算ではありません。11/18 の追加実装を踏まえて残る
作業を見積もり直し、担当と定例の間の個別作業、もう1人による確認を割り当てます。次の目標は、提案にある11/25 の
ケース・シナリオの固定と AI の確認です。その後12/3 までは統合、未見ケース、代理利用者のテスト、再現性、録画に充てます。
詳しい担当と追加時間は未決ですが、範囲の目標は決定しています。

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

## 中間（11/19）に向けて

**提出するもの**（先生から）：GitHub リポジトリのリンクと、約4分の動画。スライド・画面録画・実演、どれでも、組み合わせても
よい。録画と提出は Alex。

| 部分         | 時間 | 中身                             |
| ------------ | ---- | -------------------------------- |
| Introduction | 10秒 | チームとプロジェクトの紹介       |
| Pitch        | 30秒 | 何の問題を解くか、なぜ大事か     |
| Technology   | 30秒 | 使っている技術・モデル・ツール   |
| Code         | 1分  | 実装の一番大事なところ           |
| Demo         | 1分  | 今動くもの。途中段階の試作でよい |
| Risks        | 30秒 | 残っている課題と不確かなこと     |
| Next steps   | 30秒 | 最終までに仕上げること           |

先生は完成品を求めていない。見たいのは、意味のある実装の進み、技術のやり方が通用する証拠、完成までの確かな道筋。

**見せるもの（11/19、録画前に更新）：**

- 4路線のあんバスの出典監査と、中間の入力契約の固定。[画面の単位](units/midpoint-workspaces.md)を参照。
- 住民ログイン→入力・検証→確認→往復と用事の計算→前提・出典日時つきの結果→本人だけの保存。
- 担当者ログイン→保存・版管理した5件の基準→件数・結果の絞り込み・地理座標の地図・表。
- サーバーでの役割・所有者チェック（APIを含む）。両画面で同じエンジンを使用。
- 成立・不成立・不明の5件：人が照合済み2件、Codexが独立に出典照合し **Alex／Taka の確認待ち3件**。
  [照合記録](units/midpoint-reference-checks.md)を参照。

中間は直通バス・目的地1件・入力された徒歩時間であり、R2/R3・R5の最終要件の完了ではありません。
R1/R4は選択した路線で実演し、R7は結果に出典と前提を表示します。R5は5件の基準を保存しましたが、
追加の人による照合と未見評価が残ります。アカウントと地図の基礎はあり、最終の操作・証拠機能は残ります。

**今後：** 追加3件の人による照合、確認済み徒歩・1回の乗り換え・予約時間帯・運賃と予算、未見の一部を含む
20〜30件、シナリオR6、根拠に基づくAIと評価R8、架空の集計R9、担当者の操作・出力、代理利用者テスト、
別の学生による再現。上の12/3 の全体目標は維持します。

**録画：** [midpoint-video.md](midpoint-video.md)に従います。以前のコマンドだけの計画を更新しました。
5件の基準は個人の保存履歴とは別で、住民の保存では変わりません。11月19日にAlexが現在の変更と録画を
このリポジトリの`main`にコミット・pushするよう指示しました。[中間の動画](<../1.125 Midpoint Video.mp4>)は
4分21秒で、[リスクのスライド](<../Midpoint risks and limitations.pptx>)も含みます。アプリはローカルで実行します。

**リポジトリの見せ方：** リポジトリは非公開です。提出の前に、先生がどう見られるようにするかを決めます。

## 最終（12/3）に向けて

**提出するもの**（先生から）：

- 動いて、仕上がった実装
- GitHub リポジトリ：完全なソースと、install・run・中身の説明を書いた README
- 約3.5分の動画：問題、技術、コード、動く実演、大事なリスクや限界

**先生が言っていること：** 作るつもりのものではなく、実際に作ったものに絞る。野心的で未完成なものより、よくできたものの
ほうがよい。設計の判断を説明する（材料は `docs/units/` の Decision log）。

**完了の条件：** README を書いた人以外が、まっさらなリポジトリの写しで、README の install と run の手順をたどれる。

## まだ確認が要ること

- **授業の最終と ODPT までの作業計画（会議の議題）：** まず、作業に何時間要るか、どう分担するか、どう意思決定するかを決める。
  具体的な日付はそのあと：定例の開始時刻（18時までに終える）、12/25 と 1/1、作業枠を足すか ODPT の範囲を絞るか、ODPT を
  誰が提出するか。Taka は 12/2（昇格試験の面接）、12/19〜25（旅行）、1/8〜10（ワシントンの会議）は作業できないので、ODPT は
  1/7 までに仕上げる。締切は 1/11 09:59（ボストン時間）。Thomas は今学期は忙しい。
- **git に入った 68MB の中間の動画（会議の議題）：** 残すか、外に移すか（履歴から消すには、2人が合意した書き換えが要る）。
- **hc-003〜005 を人が確かめる：** 最後にやる。どちらが確かめてもよい。
- **公開：** リポジトリの公開が必要なら、このリポジトリではなくきれいな写しを公開する（消したファイルも git の履歴に残るため）。

## 経緯

新しい順。過去の項目は書き換えない。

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
