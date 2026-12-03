# Plan

When we build what, and who does what. What we build is in [build-brief.md](build-brief.md). This plan changes as
we go. Hours are estimates. English first, Japanese below. If the two differ, fix both.

The overall order is: class midpoint (Nov 19), class final (Dec 3), ODPT submission (Jan 11, 09:59 Boston time).
We do most of the work together in the meetings. Meetings end by 18:00. Dec 11 is off.

## Current status

Moved here from the README on Nov 27 (D-51); the README is now written for outside readers. This section is the
only place for current status (build brief §0). The latest December 2 reporting and final-video updates follow the second-round feedback, map and human-validation assessments. Earlier acceptance results apply to their recorded versions and scope; dated history is retained.

### Final video complete and class hand-in — December 3, 2026

The [final video](<../1.125 Project Final Video.mp4>) runs **3:29**. Its video and audio tracks both decoded through the end. The English and Japanese README sections link to the MP4 in the submission package on `main`. All five class acceptance checks passed within their recorded scope. The December 3 full-suite run passed **476 tests in 167.61 seconds**.

**Grader access verified on December 3.** GitHub lists the repository as public with `main` as its default branch. Signed-out requests opened the repository, README and final video page. A separate request successfully downloaded the first 32 bytes of the MP4.

**Remaining for Alex on December 3.** Submit the [project repository and README](https://github.com/limyushengalexander/Life-without-driving#readme) and [final video](https://github.com/limyushengalexander/Life-without-driving/blob/main/1.125%20Project%20Final%20Video.mp4) through the class submission site and record the confirmation.

**After hand-in**, Alex and Taka will agree on the ODPT scope. The first data check is Anna-car availability on December 4. Define the ride-log work and the public demo, assign owners and work toward the January 7 internal finish target. See [After the class final](#after-the-class-final-rough-estimate) for estimated hours and the proposed division of work.

### Final-video closing and evidence graphic — December 2, 2026

At **21:46:59.661 Boston**, Alex requested a closing that shows achieved milestones, passed checks and ODPT preparation. Updated the recording guide's closing and prepared the architecture/acceptance graphics from the existing evidence. The narration is now **469 words**, with an estimated **3:19 of speech** at the earlier measured pace; the whole edit still needs timing. The user's English introduction is preserved. No new software, live-AI or human test was run for these recording assets; the existing 476-test and scoped five-check evidence remains the source. Final recording, editing, review, synchronization and submission are still in progress. This is a video wording/process choice, with no new design or scope decision.

At **22:19:12.006 Boston**, Alex requested the original proposed conditions beside the evidence supporting each Pass. The closing graphic now uses a full-width three-column table, with the 476 automated test count separate and the original AI-tool condition explicitly scoped as not applicable. Narration and acceptance evidence are unchanged; this added no new test result or design decision.

At **23:04:39.183 Boston**, Alex requested PowerPoint format. Created a one-slide, editable PPTX of the same closing table, with native cells, text and speaker notes. It was saved, reopened and rendered in PowerPoint; the content and layout were inspected. This format conversion introduced no software/evaluation result or scope change; the video and submission remain in progress.

### GitHub synchronization and video in progress — December 2, 2026

At **17:02:57.286 Boston**, Alex reported that video work is underway and requested a push. Fetched origin and confirmed **main**, with no incoming commits. Implementation checkpoint **82f30b5** was committed and pushed to `origin/main`: the resident/reporting and planner changes, map assets, evaluation records, tests and documentation. The previously completed **476-test** run and retained-data/browser checks recorded below apply; no code changed during this push. Secrets, local databases, downloaded raw feeds and ignored QA artifacts were excluded.

Alex's edited `final-video.md` was preserved unchanged. Its expanded introduction makes the narration **453 words**; the guide's old 389-word note and section timings still need to be aligned during the user's video work. No final recording or submission completion has been reported. Remaining: finish/rehearse and record/edit/watch the video, synchronize any subsequent edits, add the final video link, confirm submission access and submit. No new design decision was made during synchronization, and current status remains only in this section and its Japanese counterpart.

**Local exceptions:** `3 testers.docx` and `3 testers round 2.docx` remain untracked and were not published in this push. The first document's text was reviewed, but its screenshot review was incomplete; reading the second returned a permission error and the elevated retry was canceled. Both originals were preserved. Their implemented changes and the previously recorded findings are included in the published code and Markdown documents.

### Resident purpose, explicit reporting and final-video walkthrough — December 2, 2026

**Implemented under D-58**, following Alex's **12:16:28.133 Boston** request: the resident form has six optional purpose choices, preserved through confirmation, next-day checks and private saves. The calculated result previews a coarse report and offers **Share with planner** separately from saving. The server verifies the resident, CSRF and signed inputs, recalculates the result, then stores only coarse report fields with feed identity and internal duplicate-control fields. Repeating the same checked input for the same account/feed adds no second check. Planner **Area patterns** defaults to **Resident-shared checks**, with the generated sample available as a separate source. Groups below five stay hidden in screens, downloads and AI evidence; unmapped origins remain **Other / unassigned**. Reports do not change the sample file, private saves or the fixed 16-outing scenario baseline. The planner AI instructions now respect the selected source. Taka's D-58 confirmation is unrecorded.

**Verification:** the final complete suite passed **476 tests in 149.14 seconds**. An earlier run had 475 passes and a label regression failure while that label fix was being completed; the focused 37-test integration run and final full run passed. Do not sum these overlapping runs. Retained-feed checks in an isolated account store showed four reports suppressed, the fifth visible, duplicate retries unchanged, and an out-of-validity result retained as unknown. The sample remained **120 shown / 0 hidden** and the reference baseline remained **8 / 7 / 1**; original timetable/baseline files were unchanged. No verification records were inserted into the user's account store.

Isolated Chrome walkthroughs exercised purpose selection, review, calculation, explicit share, planner source selection and evidence downloads. Desktop and 390-pixel screenshots were inspected with no page-wide overflow or JavaScript errors. The browser added one sixth hospital check in its isolated store; its purpose view showed **6 works / 0 no suitable / 0 unknown**, with the separate one-check purpose hidden. Both prepared scenario screens and their actual JSON downloads reproduced cut **0 / 2 / 13 / 1** and Saturday **1 / 0 / 14 / 1**. Find options compared eight candidates for the 11:35 KS trip with a 15-minute range; the leading shift was ten minutes earlier, **2 / 0 / 13 / 1**. AI was intentionally disabled in this isolated walkthrough, so the observed explanation was **Fixed explanation**; no new live-AI or human grading claim is made. Map tiles were locally simulated. The first sandboxed browser attempt timed out before inspection; the authorized retry completed. Local QA artifacts are under `.vscode/review/resident-reporting/` and `.vscode/review/reporting-smoke/`.

At **12:32:31.366**, Alex requested the screen walkthrough and final-video revision. [final-video.md](final-video.md) now has a **389-word English script**, matched Japanese translation and a **3:30** sequence: problem, technology, clinic/purpose/sharing, separate planner reports and both prepared scenarios, code/evidence, limitations. Custom changes, ranked options, city statistics and the 120-sample view are optional replacement shots. The guide explains preparing four distinct reports before filming the fifth, or showing suppression honestly, without treating checks as five people. Narration timing is estimated, not a measured final recording.

The app was restarted on **localhost:8000** with the existing accounts and retained data; login and map assets returned HTTP 200. The isolated reporting QA server on port 8002 was stopped. Changes remain local, uncommitted and unpushed on **main**. Remaining class delivery work: rehearse the revised narration, prepare the chosen report state through explicit shares, record/edit/watch the final video, coordinate the intended final files with Taka, push, verify submission access and submit. No final recording or submission completion is reported. Current status is recorded only here and below in Japanese; D-58 is registered, with no unregistered design decision.

### Second-round feedback applied — December 2, 2026

At **11:19:42.731 Boston**, Alex reported that the three participants tested again and supplied [3 testers round 2.docx](<../3 testers round 2.docx>), explicitly requesting its changes. At **11:23:36.994**, Alex also requested shortening the unmarked Area patterns prose. The report supplies screenshots and feedback, not a new per-task completion tally or timings; the earlier scoped acceptance evidence remains unchanged.

**Implemented locally on main under D-57:** removed the circled Analytics shortcut row and the two scenario-purpose cards while retaining the actual sections and scenario controls; made action buttons consistently green; moved Annaka's context to the last content panel, below explanations, downloads and version/source details; shortened grouped-result prose with longer interpretation notes under **How to read these groups**. Under the existing `--romaji` mode, trip selectors, comparison reasons, ranked options, group names, AI/fixed text and resident saved-outing lists now show Roman-letter readings alongside Japanese names. The six app area labels use explicit readings derived only when the named GTFS source stops have the expected kana. These are readings, not translations of official districts; names printed in external map tiles remain provider-supplied. Original stored names, identities, AI replies, citations, calculations and export evidence remain unchanged. Taka's confirmation of D-57 is unrecorded.

**Verification:** 34 focused display/romanization tests passed. A broader 108-case run returned **107 passed and one obsolete copy assertion failed**; the assertion was updated to the shortened wording, and its seven-test integration file then passed. Review found an eager feed-selection issue in the revised saved list; it now resolves each saved record's own feed and only falls back when needed. Both saved-list tests passed with romanization enabled/disabled, multiple feed identities, original API evidence and ownership restrictions. These runs overlap and must not be summed as a full-suite result. Isolated Chrome checks verified green controls (including downloads, sign-out and map controls), six bilingual area labels, all 60 trip-choice labels, retained scenario selectors, removed redundant elements, collapsed guidance, context placement and the fixed comparison explanation. Desktop and 390-pixel layouts were inspected; no page-wide horizontal overflow or JavaScript errors. Map tiles were simulated locally. No live-AI call or new human grade was added.

The prepared app was restarted on port 8000 using the same accounts and retained data; the QA server was stopped. Sign-in and map assets returned HTTP 200. Changes are uncommitted and unpushed on **main**. Current status is recorded only here, and D-57 is registered with no unregistered session decision.

**Remaining for the December 3 class delivery:** do a short final walkthrough of the revised screens and select footage; finish/rehearse the approximately 3.5-minute script in [final-video.md](final-video.md); record, edit and watch the exported video; synchronize the final source, README and evidence with Taka on main and push the intended files; add the final video link to README and confirm the graders can access the submission; submit the working project/repository and final video through the class channel. Record any further tester outcome separately. The initial three-user completion and independent same-snapshot reproduction checks are already closed in the December 2 assessment below, not still pending because of older dated entries. No final-video recording or submission completion has been reported.

### Combined routes and street map — December 2, 2026

At **08:12:36.265 Boston**, Alex clarified that the street map should be underneath the routes and stops in one view. **Implemented locally on main under D-56**, refining D-54: the Analytics page now overlays public GTFS shapes and neutral stop markers on an OpenStreetMap background using locally served Leaflet 1.9.4. The layers share geographic coordinates, zoom and pan; stop names open by pointer or keyboard, and **Reset map view** restores the initial extent. Tile failure leaves interactive vectors; disabling JavaScript leaves the SVG diagram. Attribution and data-scope notes remain visible. No timetable, baseline, resident record, scenario calculation or AI instruction was changed by this map update. Taka's confirmation is not recorded.

**Verification:** **76 targeted tests passed in 47.18 seconds**, covering map geometry and escaping, exact static-asset allowlisting, vendor integrity/licence, map-page security headers, permissions and existing workspace flows. The browser check found and fixed a keyboard-focus issue caused by moving a focused SVG marker. The completed isolated Chrome run verified a single map without an iframe, zoom, keyboard pan, reset, keyboard stop popup, a 390-pixel layout without page overflow, tile-failure vectors and the no-JavaScript fallback, with no JavaScript errors. A stop's projected position matched its tile coordinates to within one pixel before and after zoom/pan and after reset. Automated tile requests were intercepted and fulfilled locally (or deliberately failed): this verifies overlay behaviour, not live external tile availability. No new human session or live-AI evaluation was added.

Restarted the existing app on port 8000 with the same accounts and retained data, stopped the isolated QA server, and verified HTTP 200 for sign-in and all three map JavaScript/CSS assets. Changes remain uncommitted and unpushed on main. The three participants' planned repeat sessions have no reported results yet. Current status is recorded only here; D-56 is registered and no session decision is unregistered.

### Product wording for the next tester sessions — December 2, 2026

At **07:43:25.086 Boston**, Alex requested removing demonstration/classroom/fictional framing before asking the three participants to test again. **Implemented locally on main under D-55.** Sign-in, footer, workspace messages, planner descriptions and routine AI instructions now use normal product language, reference outings and sample checks. A small **Sample data · Outing checks, not resident counts** label remains beside generated planner statistics. Accurate source metadata, exports, historical evaluations and truthful AI answers about data origin are retained; calculation and permission logic are unchanged. Taka’s confirmation is not recorded.

**Checks:** 59 existing explanation tests and 17 planner presentation tests passed. The 30 web/integration checks passed after updating one obsolete text assertion (29 passed in the initial run, then the corrected check passed separately). Authenticated rendering checks covered seven pages using retained public data and an isolated account store, with no classroom/demo/fictional wording in their HTML; scenario export provenance remained intact. No live AI call or new 20-prompt grade was added. Restarted the existing app and verified the new sign-in copy through localhost and 127.0.0.1 with HTTP 200. The earlier full-suite result below belongs to the previous feature pass.

The user plans a second round with the three testers; **no repeat-session results have been reported yet**. Record those as new sessions with their tested version. Changes remain uncommitted and unpushed. Current status is kept here; D-55 has a register row and no session decision is unregistered.

### Tester-feedback implementation — December 2, 2026

**Implemented locally on `main`, following Alex’s 04:06:16.673 request and 04:15:04.318 explicit choice to include all suggestions.** D-53 and D-54 record the design and expanded scope; Taka’s confirmation is not recorded. No new branch, commit or push was made in this pass.

| Feedback | Result and boundary |
|---|---|
| Screen clarity | Shorter resident copy; collapsible assumptions, source/version details and AI evidence; one clear demo disclosure retained. Planner **Analytics** combines the reference baseline and separate generated groups. |
| Understandable counts and downloads | Larger comparison cards with counts/shares, explanatory scenario purposes, before/after reasons, friendly group labels and a meaningful suppressed-groups message. JSON downloads are indented without changing evidence or exposing hidden groups. |
| Map and public context | Neutral route/stop map plus an attributed online OpenStreetMap street view. Official citywide **2020** population, older-resident and inbound/outbound work/study counts are separately sourced and dated; they are not current bus demand or estimates of people helped. |
| Planner-created changes | A planner can remove one published trip, shift all its times by up to ±60 minutes, or add a same-time copy on selected service days. Added copies require existing service and feed validity; no timetable or baseline is overwritten. |
| Suggestions and AI | **Find options** compares the two prepared scenarios and 5-minute shifts up to ±30 minutes of one chosen trip, at most 14 options on at most 16 reference outings. Code ranks most improved, then fewest worsened, retaining unresolved results; the AI explains only the highest-ranked comparison on an explicit request. This is a bounded comparison, not network optimization or an operational recommendation. No AI action tool was introduced. |

**Verification:** the full suite passed **408 tests in 158.37 seconds**, with a fresh temporary folder. The first run found one old HTML-row parser assumption (407 passed, 1 failed); the test now handles nested tables and still checks the outing’s reason code. New tests exercise context validation, presentation, custom/options calculations, unchanged inputs/baseline, roles, CSRF, stale-baseline rejection, explicit AI invocation and readable exports.

Retained-feed smoke checks reproduced cut **0 / 2 / 13 / 1** and Saturday **1 / 0 / 14 / 1**, preserving baseline **aa62bad080cb…** and feed **9977c46c8d03…**. For the 11:35 KS trip with a ±15-minute search, eight options were evaluated; the highest-ranked option shifted that trip **10 minutes earlier**, giving **2 improved / 0 worsened / 13 unchanged / 1 unresolved**. Improvement follows the existing comparison rule, not a claim that every trade-off improves: `tc-001` gets home earlier but has a longer transfer wait. A single network-enabled Parley smoke request returned a checked AI explanation with citations/uncertainty; two sandbox connection attempts had correctly shown fallback. This does not replace the recorded human-reviewed 20-prompt acceptance set or establish new human grades.

Authenticated in-process requests rendered eight resident/planner screens at desktop and 390-pixel widths in an isolated headless browser. Inspected result, grouping, option and context layouts; no page-wide horizontal overflow. The online OpenStreetMap tiles loaded in the street-map rendering. The baseline’s wide detail table remains in its horizontal scroll container. Interactive computer-use tools could not initialize in this environment; these are rendering/HTTP checks, not a new observed human session. The original T1–T3 and independent reproduction evidence below remains unchanged and does not retrospectively validate the added features. Follow-up rehearsal instructions are in the [workspace unit](units/midpoint-workspaces.md#proxy-user-sessions-and-independent-reproduction) and [final-video guide](final-video.md).

The existing server was restarted with the tested code; three successive localhost/127.0.0.1 sign-in checks returned HTTP 200. Accounts, saved outings and the retained data were reused, and the isolated QA server was stopped.

**Remaining:** rehearse the new controls before deciding which to show, then record and submit the final video. Do not describe the new city counts as current demand, the bounded ranking as a globally optimal timetable, or the new screens as retested by the original three participants.

### Human validation and final acceptance — December 2, 2026

**All five proposal checks pass within their recorded scope.** Journey correctness, scenario integrity,
AI reliability and access control retain the evidence and limits in the November 29 assessment below.
**Usability + repeatability now passes for reported core-task completion and confirmed same-snapshot reproduction.**
This does not establish that the screens are intuitive or that every participant understood every result.

Alex supplied [3 testers.docx](<../3 testers.docx>) at **03:33:26.294 Boston**. It reports the following sessions
on **December 2**, using anonymous IDs. These are participant/facilitator reports, not sessions observed by Codex.

| Tester | Elapsed session time | Tasks A–E | Explanations | Main feedback retained |
|---|---|---|---|---|
| T1 | 30 minutes | All five completed without help | Mostly fixed text | Baseline map difficult to read; repeated wording and technical details overwhelm the result; suggested combining planner views and collapsing details. |
| T2 | 45 minutes | All five marked completed without help | Mostly fixed text | Strong confusion about the purpose and meaning of grouped results, despite the completion labels; empty groups and fixed explanations looked like errors; downloaded JSON was hard to read on one line. |
| T3 | 20 minutes | All five completed without help | Mostly fixed text | Scenario counts too small, reasons for the changes unclear; requested visual summaries and planner-defined changes. |

This is **15 reported unassisted task completions**. Preserve T2's statement “I have NO idea what is going on”
alongside those labels; completion is not evidence of successful understanding. Times cover whole sessions,
not time to the first result; the suggested 10–15 minutes was not a pass threshold.

The report identifies the tested local working copy as **main, based on 8399fca, with uncommitted local changes,
including the December 1 server fix**; feed **9977c46c8d03**, retrieved November 19 and valid May 15, 2026–March 31,
2027; baseline **aa62bad080cb…**, with **16 outings: 8 / 7 / 1**. This is not a claim that the clean Git commit
alone reproduces the tested application.

**Independent reproduction (M7):** Alex reported Taka's confirmation that the previously identified outside-team
participant reran the whole demo after completing README installation. At **03:36:52.851 Boston**, Alex explicitly
confirmed **“Yes—same snapshot and all results matched”** for the retained November 19 feed, baseline **8 / 7 / 1**,
cut scenario **0 improved / 2 worsened / 13 unchanged / 1 unresolved**, and Saturday addition **1 / 0 / 14 / 1**.
This closes the previously pending reproduction check on the basis of that confirmation. Taka facilitated;
he is not counted as the independent participant. The independent run's exact commit, operating system,
duration and assistance details were not supplied; do not assign the local testers' version to that run.

**Evidence review and remaining usability findings:** the report's screenshots show consistent clinic timings
and fares, the expected **0 shown / 66 hidden** small-group suppression, and labelled fixed explanations with
uncertainty and citations. They do not identify why the AI fell back. Separately inspected four local downloads
referenced in the IDE: both scenario comparisons match the counts above, and area versus combined groups match
**120 / 0** and **0 / 66**. The JSON is valid despite its single-line formatting. These local files are supporting
evidence, not artifacts from the independent participant or proof of every tester action.

Keep planner comprehension, map/count readability, clear explanations of hidden groups and fallback, and export
readability as feedback for prioritization. The report's requests to remove fictional-data wording, add maps,
population/flow statistics, combine pages or create scenarios are suggestions, not approved changes. Mostly fixed
responses do not add live-AI evidence; the separate human-reviewed 20-prompt evaluation remains the AI evidence.
Final video/submission work and any agreed usability polish remain; this acceptance update is not a claim that
all feedback has been resolved. No new engine run, live-AI call or software-test run was performed for this review.

### Local server recovery — December 1, 2026

After a connection-refused report, restarted the existing prepared demo and fixed a subsequent idle-browser
connection stall with a two-second socket I/O timeout. **4 local-server regression tests passed** and
**7 existing web tests passed**; these are targeted checks, not a new full-suite run. After the restart, three
successive HTTP checks through localhost and 127.0.0.1 returned the sign-in page with HTTP 200. The existing
data snapshot and accounts were reused. No live AI request or human tester outcome was added by this repair.

### Final demo pass conditions — November 29, 2026

Assessment at **15:59:59.715 Boston**, reconciling recorded evidence with the proposal's conditions.
Access-control wording updated at **16:20:32.981 Boston** using Alex's requested wording.
This is an evidence review, not a new engine, software-test or live-AI run.

| Check | Current assessment | Evidence and scope |
|---|---|---|
| Journey correctness | **Pass for the recorded cases and expected fields.** | 21 manually reviewed cases: 16 development plus 5 held out. They agree with the recorded expectations; the held-out first run matched 5/5 statuses and 4/4 frozen reason codes (ax-001 froze status only). |
| Scenario integrity | **Pass for the two agreed scenarios.** | Repeated comparisons and downloaded evidence match with fixed inputs and an unchanged baseline: the cut gives 0 improved / 2 worsened / 13 unchanged / 1 unresolved; Saturday addition gives 1 / 0 / 14 / 1. Six frozen human labels exist per scenario; do not claim 16 independently hand-checked scenario labels. |
| AI reliability | **Pass for the human-reviewed 20-prompt acceptance set.** | [20 correct / 0 invented / 0 missing / 0 wrong](../evals/results/r8-final-human-review-20261129.json), with citations and uncertainty. Nineteen selected answers come from the completed two-stage evaluation and one from the separately approved corrected p15; this is not a fresh all-20 run on the latest instructions. Reviewed wording notes remain retained. |
| Access control | **Pass for the implemented class scope.** | Implemented UI/API checks cover private records, roles and scenario permissions. AI-action-tool tests are now not applicable for the class project as their inclusion for the scope of ODPT is still under discussion. |
| Usability + repeatability | **Pending.** | Three proxy-user sessions were reported in progress. An outside-team student completed README setup, but reproduction of the retained-snapshot baseline and both scenarios still needs confirmation. |

The four implementation checks therefore **pass within the stated class scope and recorded evidence**.
The detailed dated evidence below is retained; the AI-action-tool portion is explicitly not applicable, not a passed test.

### AI reliability: human review complete — November 29, 2026

**Pass for the class 20-prompt condition, for the human-reviewed acceptance set.** At **15:52:47.197 Boston**,
Alex said **“p16 approved”**, completing review under D-47. The
[acceptance index](../evals/results/r8-final-human-review-20261129.json) records **20 correct / 0 invented /
0 missing / 0 wrong / 0 ungraded**. All 20 selected answers are AI responses with citations and uncertainty.
The recorded minor wording and usefulness notes, including p04/p05/p07/p09/p12/p17, remain attached.

The evidence combines the two-stage completed evaluation with the separately approved corrected p15, across
the recorded instruction versions. It is **not a fresh single-run evaluation of all 20 on the latest code**.
The [original-answer review](../evals/results/r8-final-completed-20261129-114314-human-reviewed.json) has
**19 correct / 1 ungraded**, retaining the excluded original p15; its replacement is graded in the separate
[p15 review](../evals/results/r8-p15-live-20261129-151612-human-reviewed.json). Original answers and the
historical November 25 **19 correct / 1 missing** evaluation remain unchanged.

This closes the AI-answer review only. Proxy-user outcomes, full same-snapshot reproduction (M7), and final
video work remain pending. It adds no test run or ODPT alternative-timetable search approval.

### Human approval of p17–p20 — November 29, 2026

**At this step, 19 prompts had approved answers and only p16 was pending.** At **15:46:29.896 Boston**,
Alex said **“ok p17 to 20 approved”**. The [acceptance index](../evals/results/r8-final-human-review-20261129.json)
then recorded **19 correct / 1 pending**, selecting the separately approved corrected p15. The
[original-answer human-review record](../evals/results/r8-final-completed-20261129-114314-human-reviewed.json)
then recorded **18 correct / 2 ungraded**: original p15 and p16. That approval did not cover p16.
Source answers remained unchanged. At this stage, sign-off under D-47 awaited p16's explicit approval,
subsequently recorded above.

### Human approval of corrected p15 — November 29, 2026

**At this earlier step, 15 prompts had approved answers and p16–p20 were pending.** At **15:28:22.486 Boston**,
Alex answered **“Yes”** to approve the new p15 from the separate 15:16:12 live check. Its
[human-review derivative](../evals/results/r8-p15-live-20261129-151612-human-reviewed.json) records **1 correct**.
At that point, the [acceptance index](../evals/results/r8-final-human-review-20261129.json) listed approved
original p01–p14, the newly approved p15, and original p16–p20 awaiting review, with their source
records and provenance. It selects the corrected p15 for acceptance; it is not a new 20-prompt execution.

The original completed human-review record then remained **14 correct / 6 ungraded**, with original p15
intentionally unapproved. Source answers remained unchanged. This added one human grade; the live runs and
test results retain their original scope. The subsequent p17–p20 approval is recorded above.

### p15 uncertainty correction — November 29, 2026

At **15:10:58.977 Boston**, Alex approved the original p11–p14 and requested an actual correction to p15.
The original p15's counts and journey effects match the supplied comparison, but its statement that outing
dates are not supplied is too broad: hc-004, hc-005 and tc-002 have dates in their reason text, although
hc-002's date is absent. The correction makes missing-information claims specific to the relevant outing
and recognizes supplied reason text as evidence. The planner instructions now require those checks and forbid
inferring missing dates from scenario titles or internal identifiers. The original p15 is **not approved**
and remains unchanged; journey calculations, validation guards and fallback behavior are unchanged.

A [separate live p15 retry](../evals/results/r8-p15-live-20261129-151612.json) ran at **15:16:12–15:16:37 Boston**
and displayed one AI answer with no rejection, fallback or flag. It now says: **“DATA does not state the travel
date or day of week for hc-002.”** It preserves hc-005's supplied date and unknown status, the **1 improved /
0 worsened / 14 unchanged / 1 unresolved** result, and the supplied journey and fare facts. Content review
proposed the new answer as correct; Alex approved it at **15:28:22.486 Boston** in the separate human-review
derivative linked above. The raw live record retains its original null grade.

The actual provider input and output are retained separately. The retry does not manually rewrite the original
answer, replace a row in the completed 20-prompt record, or count as a new full evaluation. The original p15
and the new response are distinct evidence; at the 15:28:22.486 approval, the original-answer human-review
record was still **14 correct / 6 ungraded**.

The **73 explanation/evaluation tests passed in 11.04 seconds** after the final instruction edit. The
[first targeted attempt](../evals/results/r8-p15-live-20261129-151439.json) returned an API connection error
and the existing fixed summary, with no model reply. That record is retained and is not evidence of a
corrected AI answer. The successful retry above is a different record. The running server was not restarted;
load the revised instructions only when no tester session is active.

### Next-day control and explanation wording — November 29, 2026

Alex requested the p06/p08/p10 refinements at **13:43:40.400 Boston** and chose a dated **Check next day**
button at **13:46:21.338**. The resident result now offers a calculation for the selected outing date + 1,
with every other input unchanged. Clicking the dated button is explicit confirmation through the existing
resident calculation flow; it does not invoke AI or save anything. D-52 records Alex's choice; Taka's
confirmation has not been recorded, so the joint register entry stays open.

For p06's original tc-002 inputs, a separate read-only calculation for **2026-11-24** gives
**works by the published timetable**: destination arrival **08:33**, appointment **09:00–10:30**, home **12:13**
before the **13:00** deadline. This is a fresh engine result, not a revision of p06's recorded answer about
November 23, and it is not an additional human-checked case or held-out run.

Resident AI instructions now describe missing taxi information as **not included in this version yet**, without
promising availability or future coverage. Planner comparison introductions use **a small set of reference
outings, without resident or passenger counts**. The scenario screen separately identifies those outings as
fictional demonstration data; the AI must also explain their origin truthfully if asked.

Validation: **35 next-day/workspace/security/integration tests passed**, including eight new next-day cases;
**73 explanation/evaluation tests passed** after the wording edits. The separate
[two-prompt live check](../evals/results/r8-wording-live-20261129-140100.json) displayed p08 and p10 as AI
answers with no fallback, rejection or flag. Content review proposes both as correct with the requested wording;
both grades remain unset. These are checks of the revised prompts, not a rerun of all 20.

The feature work preserved the completed 20-answer record and the human grades recorded at that point.
Those feature requests were not grading approvals; Alex separately approved the original p06–p10 at 14:32:53.621 Boston, as recorded below. Restart the local server when no tester session is active to load
the new button and instructions; the work did not interrupt the running server.

### Budget continuation and human review — November 29, 2026

**All 20 approved prompts now have live answers, completed in two stages.** Alex reported the budget update at
11:29:42.939 and requested only the five remaining prompts at 11:31:28.299 Boston. The
[continuation](../evals/results/r8-budget-continuation-20261129-114314.json) ran p16–p20 at 11:43:14–11:45:05,
with the exact same code, model, questions and provider inputs. It returned five AI answers, with no rejected
answers, fallbacks or flags. No production code, credential or budget setting was changed in this continuation.

The [completed record](../evals/results/r8-final-completed-20261129-114314.json) preserves the original p01–p15
exactly and identifies both source files, their hashes and each row's source. This is a **budget continuation,
not a fresh single-batch run**. The original interrupted record and budget errors remain unchanged.

The earlier draft content review proposed **20 correct / 0 invented / 0 missing / 0 wrong**. All 20 were
displayed as AI answers; the original proposals and wording notes remain in the
[review report](../evals/results/r8-final-completed-20261129-114314-review.html). Human review subsequently
identified p15's overly broad date-absence statement and requested its correction, as recorded above.
Alex approved **p01–p05 as correct at 13:11:39.359 Boston**, after reviewing the original text and English
translations, with the stated wording notes retained. Alex then approved the **original p06–p10 as correct at
14:32:53.621 Boston**, after their English review and uncertainty notes. This does not grade the separate,
later p08/p10 wording checks. The [human-review record](../evals/results/r8-final-completed-20261129-114314-human-reviewed.json)
had **14 correct / 6 ungraded** after Alex approved the **original p11–p14 at 15:10:58.977 Boston**.
The same message requested changes to p15; it did not approve that answer. At that point, original p15–p20
were ungraded. The later approvals of the separate corrected p15 and original p17–p20 are recorded above.
These approval events and the reviewed wording notes are retained. Source evaluations and the dated
AI-proposal report remain unchanged. At the 15:46 approval stage, only p16 was pending;
the 15:52:47.197 approval above closes that review under D-47. The
historical 19-correct/1-missing result is unchanged, and the previous 73-test result applied to that continuation's
unchanged code hash; it was not a new test run. A server started before the earlier instruction changes needs a restart to load
them; no ongoing tester session was interrupted.

### Earlier AI rechecks — November 29, 2026, 04:28–04:51

**At 04:28–04:51, the historical qualified assessment had not become a full pass.** The original p16 question had
correctly grounded live answers in the [separate pilot](../evals/results/r8-p16-live-20261129-042840.json) and
both subsequent completed live batches. It explicitly says no replacement timetable has been evaluated and
reports only the supplied cut-scenario effects. These are draft semantic findings, not human grades.

The complete approved prompt set was kept unchanged, with expected answers and human notes excluded from
provider DATA. The same 16 development cases and stored baseline were used; no held-out case was rerun.
All times below are Boston on November 29. Each run is retained separately; no successful answer is spliced
into another run.

| Run started | Technical outcome | Review finding / remaining gap |
|---|---|---|
| [04:32:36](../evals/results/r8-final-live-20261129-043236.json) | 20 AI answers displayed. | Draft review found contradictory uncertainty in p01 and p14. Model instructions were clarified; this is not a passing run merely because validation accepted the replies. |
| [04:41:42](../evals/results/r8-final-live-20261129-044142.json) | 19 AI answers displayed; p06 discarded for an invalid citation. | Draft review: 19 correct / 1 missing. The p06 fixed display was safe but omitted the requested date-specific explanation; complete citation-path guidance was added. p16 itself answered correctly. |
| [04:48:08](../evals/results/r8-final-live-20261129-044808.json) | 15 AI answers displayed; p16–p20 used fixed text after provider errors. | Parley returned **HTTP 402 / BUDGET_EXCEEDED: this API key has reached its monthly budget limit**. Draft review: 15 correct / 5 missing question-specific answers. p06 is now correctly displayed with valid citations. This does not show a regression in p16's model answer: no model reply was returned for it in this run. |

The final instruction revision passed **73 explanation/evaluation tests (14.31 seconds)**. It clarifies
uncertainty, reason scope, fare comparisons, group/reference separation and complete citation paths; it changes
neither journey calculations nor the accepted fallback. These instructions reduce observed problems but do not
prove all future prose correct. The original **19 correct / 1 missing / 0 invented / 0 wrong** record is unchanged.
At this stage, all new authoritative `grade` fields were `null`. The [dated review report](../evals/results/r8-final-live-20261129-044808-review.html)
contains the actual displayed answers, English summaries and AI-proposed grades; it is not a human sign-off.

The budget interruption above was resolved by the later five-prompt continuation. Human review was still
required at that stage; its completion is recorded above. Original records preserve what happened at each stage.

### Human validation update — November 29, 2026

Alex reported the following at **04:18:16.074 Boston**, with clarifications at **04:18:56.323** and **04:20:09.845**.
These are user-reported observations; the download/setup report is separate from the earlier run in Taka's own checkout.

| Item | Current status | Next evidence |
|---|---|---|
| Three proxy-user sessions | **In progress.** Alex is running the three sessions; individual A–E outcomes have not yet been reported. | Record each anonymous tester's completed/uncompleted tasks, assistance, problems and any retest using the [protocol](units/midpoint-workspaces.md#proxy-user-sessions-and-independent-reproduction). |
| Outside-team README download and setup | **Completed, as reported by Alex.** Alex explicitly confirmed that the person was outside the build team, with Taka facilitating. | Record the anonymous run details when available; do not describe this as Taka himself performing the independent test. |
| Full same-snapshot reproduction (M7) | **Awaiting confirmation.** Alex needs to confirm with Taka whether that person also ran the demo on the retained snapshot and reproduced the 16-case baseline and both scenarios. Setup completion alone does not establish this result. | Confirm baseline **8 works / 7 no suitable journey / 1 unable to determine**, cut scenario **0 improved / 2 worsened / 13 unchanged / 1 unresolved**, and Saturday addition **1 / 0 / 14 / 1**, using the same audited feed. Retain the tested commit/feed identity and any assistance in the record. |
| Combined usability + repeatability condition | **In progress, not yet fully met.** Outside-team setup is now reported; the three usability outcomes and same-snapshot result confirmation remain outstanding. | Close the condition after recording those outcomes; M7's agreed definition is unchanged. |

The class final keeps the **two agreed scenarios (D-44)**. Alex agreed to finish the existing human checks and
video rather than add alternative-timetable work now. Automatic change search remains an open ODPT proposal
(D-32); this does not approve or implement that feature. Journey correctness, scenario integrity and access control retain the November 28 conclusions;
AI reliability is superseded by the November 29 recheck above.

### Final demo pass conditions — November 28, 2026

Assessment for **November 28, 2026 (Boston)**, based on checked-out `main` commit `8399fca` and the recorded evidence below.
This is the current assessment of the five proposed pass conditions in the supplied proposal slide; it is not
a new test run, a regrading of the historical AI evaluation, or a change to the agreed requirements.

| Check | Proposed pass condition | Status on Nov 28 | Evidence and qualification |
|---|---|---|---|
| Journey correctness | 20–30 manually checked cases agree, including a held-out subset. | **Pass for the recorded cases and expected fields.** | **21 = 16 development + 5 held out.** The development files record human review; Alex completed tc-005–011 on Nov 27. Taka reviewed the held-out expectations before their first engine run, and all five matched. [Reference review](units/midpoint-reference-checks.md), [held-out review](../heldout/manifest.json), [first-run results](../heldout/first-run-20261127-1527.json). This is not proof for all possible journeys; ax-001 froze status only. |
| Scenario integrity | Repeatable before-and-after results include journeys made worse. | **Pass for the two agreed scenarios.** | On the fixed 16-case baseline, removing the 11:35 KS trip gives **0 improved / 2 worsened / 13 unchanged / 1 unresolved** (worse: hc-001 and tc-001). Adding the weekday 18:05 KS trip on Saturdays gives **1 / 0 / 14 / 1** (improved: hc-002). Repeated comparisons and downloaded evidence matched; original inputs, the stored baseline and the source timetable stayed unchanged. [Scenario contract and checks](units/r6-scenario-comparison.md). Six frozen human labels exist per scenario; do not describe all 16 scenario labels as independently hand-checked. |
| AI reliability | 20 test prompts: zero invented critical facts, with citations or explicit uncertainty. | **Qualified pass: original evaluation plus separately corrected and accepted fallback.** | The [historical 20-prompt run](../evals/results/r8-20261125-1128.json) remains **19 correct / 1 missing / 0 invented / 0 wrong** displayed answers. All 19 AI answers have citations and uncertainty. The missing p16 answer was the old generic fallback; its replacement now states that the requested answer is unverified and provides citations and uncertainty. Twelve regression cases and a [separate replay](../evals/results/r8-p16-fallback-replay-20261127-164143.json) check the correction; Alex accepted it Nov 27. Report these together, preserving the old grade. **Do not claim 20/20 correct or a fresh post-fix 20-prompt evaluation.** Replay row grades remain unset, and the checks do not prove every AI sentence correct. |
| Access control | Direct UI, API and AI-tool tests block other users' private data and unauthorised scenario changes. | **Qualified pass for implemented UI/API; AI-tool portion not applicable.** | Role, private-record ownership, planner-only operations and CSRF are covered by the [workspace](../tests/test_midpoint_web.py), [integrated-workspace](../tests/test_integrated_workspaces.py), [access](../tests/test_access.py) and [web-security](../tests/test_web_security.py) tests. Alex also observed direct resident access to `/planner` return Forbidden. The AI has no action tools; do not claim that AI-tool permission tests passed. |
| Usability + repeatability | 3 proxy testers complete the core tasks; another student can run the documented demo from the same data snapshot. | **Pending — this condition is not yet met.** | Three testers are available, but no completed T1/T2/T3 results have been reported. Each must attempt resident and planner tasks A–E, with help and blockers recorded separately. Taka will facilitate the outside-team student's fresh-clone, same-snapshot reproduction. His successful Nov 27 run in his own existing macOS checkout is useful supporting evidence but does **not** meet M7 as written. The agenda item about changing how M7 is counted remains undecided. [Human-test protocol](units/midpoint-workspaces.md#proxy-user-sessions-and-independent-reproduction). |

**Next evidence to collect:** Alex records each of the three proxy sessions and any retest after a blocking fix;
Taka facilitates and records the outside-team student's fresh setup and result reproduction. Put the actual
outcomes in this Current status section. Do not count availability, a builder's rehearsal or AI-assisted setup
as completion of those human checks. The qualified AI report above does not introduce a new live-evaluation gate.

The recorded full software suite is **322 passed, no skips** on Nov 27; **73 explanation/evaluation tests**
also passed after the prompt-only clarification. These are software-test runs, not additional manually checked
journeys, and their counts overlap. The 3.5-minute final recording and submission/access arrangements are
separate remaining deliverables, not additional rows of this five-condition assessment.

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

### 2026-11-29 04:20:09.845 — Record the human-testing update and its limits

- **Question:** Alex reported progress on the proxy sessions and README setup, then clarified who performed setup and what still needs confirmation.
- **Process:** distinguish the reported download/setup from demonstration-result reproduction; record the observations and remaining evidence only in Current status.
- **Scope:** retain the two agreed class scenarios and existing M7 definition; the automatic-search proposal remains open. No new feature, acceptance criterion or design decision is introduced.
- **Body changes:** add the bilingual Nov 29 update and revise the M7 agenda pointer; retain the Nov 28 assessment and earlier history.

### 2026-11-28 21:16:17.193 — Review the five final-demo pass conditions

- **Question:** Alex asked for the proposal's five pass conditions to be assessed and added as current status for Nov 28.
- **Process:** reconcile the existing case, scenario, AI, permission and human-test records; place the bilingual assessment in Current status, with qualifications beside each claim.
- **Scope:** this records evidence against existing criteria; it does not change a requirement, mark an unreported human session complete, or regrade an earlier evaluation. No new design decision is introduced.
- **Body changes:** add the dated assessment and next evidence to collect; preserve earlier dated records and open agenda items.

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
以下の最新の12月2日の報告機能・最終動画更新は、2回目の意見・統合地図・人による検証の後のものです。過去の受入結果は記録した版と範囲についての根拠であり、日付付きの履歴を保持します。

### 最終動画が完成、授業の提出準備 — 2026年12月3日

[最終動画](<../1.125 Project Final Video.mp4>)は**3分29秒**で、音声・映像とも終端までデコードできました。英語・日本語の README から `main` の提出一式に含まれる MP4 を開けます。授業版の受入5項目は記録された範囲で合格し、12月3日の全自動テストは**476件合格（167.61秒）**でした。

**12月3日に採点者のアクセスを確認しました。** GitHub 上でリポジトリは公開され、既定のブランチは `main` です。ログインせずにリポジトリ、README、最終動画のページを開き、MP4 の先頭32バイトもダウンロードできました。

**12月3日のAlexの残作業。** 授業の提出サイトで[リポジトリと README](https://github.com/limyushengalexander/Life-without-driving#readme)と[最終動画](https://github.com/limyushengalexander/Life-without-driving/blob/main/1.125%20Project%20Final%20Video.mp4)を提出し、受領確認を記録します。

**提出後**はAlexとTakaがODPT版の範囲を決めます。12月4日にAnna-carのデータの有無を確認し、乗車ログと公開デモの作業と担当を決め、1月7日の内部完成目標に向けて進めます。

### 最終動画の締めと根拠の図 — 2026年12月2日

Alexは**ボストン21:46:59.661**に、達成したマイルストーン、合格した確認項目、ODPTの準備を締めに示すよう依頼しました。録画ガイドの締めを更新し、既存の根拠から構成図と受入結果の図を用意しました。原稿は**469語**、以前の速度で発話約**3分19秒**で、完成動画全体の時間調整が必要です。ユーザーの英語の導入は保持しています。この素材作成で新たなソフトウェア・実AI・人のテストは行っておらず、既存の476件と範囲を限定した5項目の根拠を使います。録画・編集・確認・同期・提出は作業中です。動画内の表現・手順の選択であり、新たな設計や範囲の決定はありません。

**ボストン22:19:12.006**にAlexが元の合格条件と各Passの根拠の併記を依頼しました。終了画面は全幅の3列表とし、476件の自動テストを別行に、元のAI操作ツールの条件は対象外と明示しています。原稿と受入根拠は変更せず、新たなテスト結果や設計決定も追加していません。

**ボストン23:04:39.183**にAlexがPowerPoint形式を依頼しました。同じ終了表を、ネイティブの表・テキストと発表者ノートを持つ編集可能な1枚のPPTXにしました。PowerPointで保存・再オープン・画像出力し、内容と配置を確認しました。形式変換による新たなソフトウェア／評価結果や範囲の変更はなく、動画と提出は引き続き作業中です。

### GitHub同期と動画の作業中 — 2026年12月2日

Alexは**ボストン17:02:57.286**に動画を作業中と報告し、pushを依頼しました。originを取得し、**main**で取り込みが必要なコミットはないと確認。実装の区切り**82f30b5**をコミットして`origin/main`へpushしました。住民の目的・報告、担当者の機能、地図素材、評価記録、テスト、文書を含みます。前に完了した**476件**のテストと保持データ・ブラウザー検査が対応し、このpush中にコードは変更していません。秘密情報、ローカルDB、取得した生フィード、無視対象のQA素材は含めていません。

Alexが編集した`final-video.md`は変更せず保持しました。長くした導入によりナレーションは**453語**で、古い389語の注記と節ごとの時間は動画作業中に整合させる必要があります。最終録画・提出の完了は未報告です。残る作業は原稿の仕上げと練習、録画・編集・書き出し確認、以後の変更の同期、最終動画リンクの追加、提出先アクセス確認と提出です。同期で新しい設計判断は行わず、現在の状況はこの節と英語の対応節だけに記録します。

**ローカルに残したもの：** `3 testers.docx`と`3 testers round 2.docx`は未追跡のまま、今回のpushに含めていません。1つ目は本文を確認しましたが画像確認は未完了、2つ目は読み取り権限エラーとなり、権限を上げた再試行はキャンセルされました。両原本は保持しています。実装した変更と以前に記録した所見は、公開したコードとMarkdown文書に含まれます。

### 住民の目的・明示的報告と最終動画の画面確認 — 2026年12月2日

**D-58に基づき実装：** Alexの**ボストン12:16:28.133**の依頼により、住民フォームに任意の目的6択を追加し、確認・翌日判定・非公開保存でも保持します。計算結果で粗い報告内容を示し、保存とは別の**Share with planner**で共有します。サーバーが住民ロール・CSRF・署名付き入力を検証し、結果を再計算して、粗い項目・フィード識別・内部の重複防止項目だけを報告用に保存します。同じアカウント・フィード・判定入力の再送で件数は増えません。担当者の**Area patterns**は**Resident-shared checks**を既定とし、生成サンプルは別の出典として選べます。5件未満の群は画面・出力・AI根拠から除外し、対応のない起点は**Other / unassigned**のままです。報告はサンプルファイル、非公開保存、16件の比較基準を変更しません。担当者AIも出典を区別します。TakaのD-58確認は未記録です。

**検査：** 最終の全テストは**476件合格、149.14秒**。前の実行では表示ラベルの修正完了中に475件合格・1件失敗でしたが、対象の統合37件と最終の全実行が合格しました。重複する実行を足しません。保持フィードと隔離アカウントで、4件は非表示、5件目で表示、再送で増えず、有効期間外の結果は不明のままと確認しました。サンプルは**120表示／0非表示群**、基準は**8／7／1**を保持し、元の時刻表・基準は未変更です。検査用報告は利用者のアカウントDBに入れていません。

隔離Chromeで目的選択・確認・計算・共有・担当者の出典選択・根拠出力を操作。デスクトップと390ピクセル幅を目視し、ページ全体の横はみ出しやJavaScriptエラーはありません。ブラウザーが隔離DBに6件目の病院チェックを追加し、目的別では**成功6／不適合0／不明0**を表示、別目的の1件は非表示でした。2つの比較画面と実際のJSON出力は、減便**0／2／13／1**、土曜追加**1／0／14／1**を再現。11:35 KS便の±15分の候補比較は8件、首位は10分前倒しで**2／0／13／1**でした。隔離検査ではAIを無効にし、**Fixed explanation**を観察したため、新しい実AI評価や人による採点とはしません。地図タイルはローカル模擬です。最初のサンドボックス内ブラウザーは画面確認前にタイムアウトし、許可された再実行で完了しました。ローカル根拠は`.vscode/review/resident-reporting/`と`.vscode/review/reporting-smoke/`にあります。

Alexは**12:32:31.366**に画面確認と最終動画の更新を依頼。[final-video.md](final-video.md)は**英語389語**、対応する日本語訳と**3分30秒**の流れになりました。問題、技術、病院外出・目的・共有、別の担当者集計と2つの比較、コード・根拠、限界を示します。独自変更、候補順位、市の統計、120件サンプルは差し替え用の任意映像です。先に異なる4件を共有して5件目を撮る手順、または非表示を正しく示す手順を明記し、5人の住民とは扱いません。時間は推定で、完成動画の実測ではありません。

既存アカウントと保持データのまま**localhost:8000**を再起動し、ログインと地図素材のHTTP 200を確認しました。8002番の隔離報告QAサーバーは停止しました。変更は**main**のローカルのみで未コミット・未pushです。残る授業提出作業は原稿練習、明示共有による撮影用状態の準備、録画・編集・書き出し後確認、Takaとの最終ファイル調整、push、提出先のアクセス確認と提出です。録画・提出完了は未報告。現在の状況はこの節と上の英語節だけに記録し、D-58登録済みで未登録の設計判断はありません。

### 2回目の意見を反映 — 2026年12月2日

Alexは**ボストン11:19:42.731**に、3人が再び試したと報告して[3 testers round 2.docx](<../3 testers round 2.docx>)を提出し、変更を明示的に依頼しました。**11:23:36.994**には印のないArea patternsの説明文も短くするよう依頼しました。報告は画像と意見で、新しい課題ごとの完了件数や所要時間ではないため、以前の範囲を限定した受入の根拠はそのままです。

**D-57に基づきローカルのmainに反映：** Analyticsで囲まれたショートカット行とシナリオ目的の2枚のカードを外し、実際の節とシナリオ操作は保持。操作ボタンを緑で統一し、市の背景を説明・ダウンロード・版と出典の詳細より後の最後の内容パネルに移動しました。集計の説明を短くし、長い解釈の注記を**How to read these groups**に折り畳みました。既存の`--romaji`モードでは便の選択肢、比較理由、候補の順位、地域名、AI／固定説明、住民の保存一覧に日本語名とローマ字の読みを併記します。6つのアプリ用地域ラベルは、指定したGTFS停留所のかなが一致した場合だけ、明示した対応から読みを導出します。公式地区名の翻訳ではなく読みであり、外部の地図タイルに印刷された文字は提供元のままです。保存名・識別子・元のAI回答・参照パス・計算・出力の根拠は変更していません。D-57についてTakaの確認は未記録です。

**検査：** 表示・ローマ字の対象34件が合格。広い108件の実行では**107件合格、古い文言のアサーション1件が失敗**しました。短くした文言に合わせてアサーションを更新し、対象の統合テストファイル7件が合格しました。レビューで保存一覧の不要なフィード選択を発見し、保存記録のフィードを使い、欠けているときだけ選択に戻すよう修正。ローマ字の有効／無効、複数フィードの識別、元のAPI根拠、所有権を確かめる保存一覧の2件が合格しました。これらは重複するので全テスト件数として足しません。隔離Chromeで緑の操作（出力・サインアウト・地図を含む）、地域6件と便60件の併記、シナリオ選択の保持、重複要素の除去、折り畳み説明、市の背景の位置、固定比較説明を確認しました。デスクトップと390ピクセル幅を目視し、ページ全体の横はみ出しやJavaScriptエラーはありません。地図タイルはローカルで模擬し、実AIや新しい人による採点は追加していません。

同じアカウントと保持データで8000番の準備済みアプリを再起動し、QAサーバーを停止しました。ログインと地図素材でHTTP 200を確認。変更は**main**で未コミット・未pushです。現在の状況はこの節だけに記録し、D-57は登録済みで、未登録の意思決定はありません。

**12月3日の授業提出までに残ること：** 更新した画面を短く一通り確認し映像を選ぶ、[final-video.md](final-video.md)の約3分半の原稿を仕上げて練習する、録画・編集・書き出し後の通し視聴、Takaとmain上の最終ソース・README・根拠を同期して必要なファイルをpushし、READMEに最終動画のリンクを追加して評価者が提出物を開けることを確認し、動くプロジェクト／リポジトリと最終動画を授業の提出先へ提出する。追加のテスター結果は別に記録します。最初の3人の課題完了と第三者による同じデータでの再現は下の12月2日の評価で完了しており、古い日付の未完了欄を現在の未完了と扱いません。最終動画の録画完了や提出完了はまだ報告されていません。

### 路線と街路地図を1つに統合 — 2026年12月2日

Alexは**ボストン08:12:36.265**に、街路地図を路線・停留所の下に重ね、1つの図にする意図を明確にしました。**D-54を具体化するD-56に基づき、ローカルのmainに実装しました。** Analyticsはローカル配信のLeaflet 1.9.4を使い、公開GTFSの形状と中立の停留所をOpenStreetMapの背景に重ねます。地理座標・移動・拡大を共有し、ポインターまたはキーボードで停留所名を表示、**Reset map view**で初期範囲へ戻ります。タイル読込失敗時も線と点を操作でき、JavaScript無効時にはSVG図を残します。出典と範囲の注記も保持します。この地図更新で時刻表・基準結果・住民記録・シナリオ計算・AI指示は変更していません。Takaの確認は未記録です。

**検査：76件の対象テストが47.18秒で合格。** 地図の座標とエスケープ、静的素材の厳密な許可リスト、外部ライブラリの整合性とライセンス、地図ページのセキュリティヘッダー、権限と既存画面の流れを対象としました。ブラウザー検査で、フォーカス中のSVG要素の移動によるキーボード操作の問題を発見し修正しました。完了した隔離Chrome検査は、iframeなしの1つの地図、拡大、キーボード移動、リセット、キーボードによる停留所表示、390ピクセル幅でページ全体の横はみ出しがないこと、タイル失敗時の線と点、JavaScriptなしの代替表示を確認し、JavaScriptエラーはありませんでした。停留所の位置とタイル座標の差は拡大・移動の前後およびリセット後で1ピクセル未満でした。自動検査のタイル要求はローカルで差し替え、失敗時の動作も再現したため、重なりの動作を検証したもので、外部タイルの実際の可用性を確認したものではありません。新しい人のセッションや実AI評価は加えていません。

同じアカウントと保持データで8000番の既存アプリを再起動し、隔離QAサーバーを停止、ログインと地図用JavaScript／CSSの3素材でHTTP 200を確認しました。変更はmainで未コミット・未pushです。予定されている3人の再テスト結果はまだ報告されていません。今の状態はこの節だけに記録し、D-56は登録済みで、未登録の意思決定はありません。

### 次のテスター確認に向けた製品向けの文言 — 2026年12月2日

Alexは**ボストン07:43:25.086**に、3人へ再テストを頼む前に、デモ・授業・架空という画面の表現を外すよう依頼しました。**D-55に基づきローカルのmainに反映しました。** ログイン・フッター・画面メッセージ・シナリオ説明・通常のAI指示を、製品向けの表現と参照外出／サンプル判定に変更。生成した担当者統計のそばには短い**Sample data · Outing checks, not resident counts**の表示を残します。出典メタデータ・出力・過去の評価と、データの由来を聞かれたときの正確なAI回答は保持し、計算・権限の処理は変更していません。Takaの確認は未記録です。

**検査：** 既存AI説明テスト59件、担当者表示テスト17件が合格。Web／統合30件は古い文言のアサーション1件を更新して合格しました（初回29件合格、その後に修正した1件を単独で合格）。保持した公開データと隔離アカウントで7画面を認証付き描画し、HTMLに授業／デモ／架空の表現がないことと、シナリオ出力の由来が残ることを確認しました。実AIの呼び出しや20問の新しい採点は加えていません。既存アプリを再起動し、localhostと127.0.0.1で新しいログイン表現とHTTP 200を確認。下の全テスト結果は前の機能追加時のものです。

ユーザーは3人による2回目の確認を予定していますが、**再確認の結果はまだ報告されていません**。テストした版とともに別セッションとして記録してください。変更は未コミット・未pushです。今の状態はこの節だけに記録し、D-55の登録があり、未登録の意思決定はありません。

### テスターの意見を反映した実装 — 2026年12月2日

**Alexの04:06:16.673の依頼と、04:15:04.318の「すべての提案を含める」という明示的な選択に従い、ローカルの`main`に実装しました。** 設計と拡張範囲はD-53・D-54に登録し、Takaの確認は未記録です。この作業では新ブランチ・コミット・pushを行っていません。

| 意見 | 反映した内容と範囲 |
|---|---|
| 画面の分かりやすさ | 住民向け文を短くし、前提・出典／版・AIの根拠を折りたたみました。デモデータの明示は保持。担当者の**Analytics**で基準と別の生成集計をまとめて表示します。 |
| 件数と出力 | 大きな件数・割合カード、変更の目的、前後の理由、分かりやすい集計名、非表示群の案内を追加。JSONを字下げし、根拠の内容と小集団の非表示を保持します。 |
| 地図と公開背景データ | 結果記号を外した路線・停留所図と、出典付きオンラインOpenStreetMap道路地図。市全域の**2020年**人口・高齢者人口・通勤通学流出入を別枠で出典／年付き表示。現在のバス需要や便益人数ではありません。 |
| 担当者による変更 | 公開便1本の削除、全停留所時刻の±60分以内の移動、指定曜日への同時刻コピーを試せます。追加は既存運行がありフィード有効期間内の日だけで、時刻表や基準は上書きしません。 |
| 提案とAI | **Find options**は既定2案と、選んだ1便を5分刻みで最大±30分動かす案を比較。最大14案・16外出で、コードが改善最多、次に悪化最少の順に並べ、未解決を保持します。AIは明示要求時に最上位1案だけを説明します。限定比較であり、全路線最適化や運行の推奨承認ではありません。AIアクションツールは導入していません。 |

**検証：** 新しい一時フォルダで全**408テストが158.37秒で合格**。初回は以前のHTML行抽出の前提に1件不適合（407合格・1失敗）があり、入れ子の表を処理するようテストを修正し、理由コードの確認は維持しました。新しい検査は背景データ、表示、独自変更・候補比較、入力と基準の不変性、役割・CSRF・古い基準拒否、明示AI要求、読みやすい出力を対象とします。

保持したフィードで削除**0/2/13/1**、土曜追加**1/0/14/1**を再現し、基準**aa62bad080cb…**とフィード**9977c46c8d03…**を保持しました。11:35 KS便を±15分で比較した8案では、**10分早める**案が最上位で、**改善2・悪化0・不変13・未解決1**でした。改善は既存の比較規則によるもので、すべての面の改善ではありません。`tc-001`は帰宅が早まる一方、乗換待ち時間が長くなります。ネットワーク許可後のParley1件の確認では引用・不確実性付きの検査済みAI説明を返しました。サンドボックス内の接続2回は定型文に切り替わりました。従来の人が採点した20問評価の置き換えや、新たな人の採点ではありません。

認証付きのアプリ内要求から住民／担当者8画面を出力し、隔離したヘッドレスブラウザーでデスクトップ幅と390ピクセル幅を描画しました。結果・集計・候補・背景データの配置を確認し、ページ全体の横はみ出しはありません。道路地図の描画ではオンラインOpenStreetMapタイルも読み込まれました。基準の詳細表は横スクロール枠を使います。対話型の画面操作ツールはこの環境で初期化できず、描画／HTTP検査であって新しい人のセッションではありません。下のT1〜T3と独立再現の根拠は変更せず、追加機能を遡って検証したことにしません。[単位の追試手順](units/midpoint-workspaces.md#proxy-user-sessions-and-independent-reproduction)と[最終動画ガイド](final-video.md)を参照してください。

検査済みコードで既存サーバーを再起動し、localhost／127.0.0.1から連続3回のログインページ確認でHTTP 200を返しました。アカウント・保存外出・保持データは再利用し、隔離QAサーバーは停止しました。

**残り：** 新しい操作をリハーサルして動画に含める内容を選び、最終動画を収録・提出します。市の過去の数値を現在の需要、限定順位を全体最適な時刻表、新画面を元の3人が再確認済みと説明しないでください。

### 人による検証と最終受入 — 2026年12月2日

**提案の5項目は、記録した範囲においてすべて合格です。** 経路判定・シナリオの整合性・AIの信頼性・アクセス制御は、
下に残す11月29日の根拠と限界を維持します。**使いやすさと再現性は、報告された中核タスクの完了と、確認された同一データ版の再現について合格です。**
画面が直感的であることや、全員がすべての結果を理解したことを証明するものではありません。

Alexは**ボストン時間03:33:26.294**に[3 testers.docx](<../3 testers.docx>)を提出しました。
匿名IDで**12月2日**の以下のセッションを記録しています。参加者・進行役からの報告で、Codexが直接観察したものではありません。

| テスター | セッション全体の時間 | A〜Eのタスク | 説明 | 保持する主な意見 |
|---|---|---|---|---|
| T1 | 30分 | 5件とも支援なしで完了 | 主に定型文 | 基準の地図が見づらく、繰り返しの表現や技術的詳細が多い。担当者の画面の統合や詳細の折りたたみを提案。 |
| T2 | 45分 | 5件とも支援なしで完了と記載 | 主に定型文 | 完了の記載がある一方、集計の目的・意味を強く疑問視。空の集計と定型説明をエラーと感じ、1行のJSONを読みにくいと指摘。 |
| T3 | 20分 | 5件とも支援なしで完了 | 主に定型文 | シナリオの件数表示が小さく、変更の理由が不明確。図による要約や担当者が変更を作る機能を提案。 |

**支援なしのタスク完了は報告上15件**です。T2の「何が起きているのか全く分からない」という発言も一緒に残し、
完了を理解の証明とはしません。時間は最初の結果までではなくセッション全体です。目安の10〜15分は合否の上限ではありません。

報告された環境は**main、8399fcaを基に未コミットのローカル変更を含む版（12月1日のサーバー修正を含む）**、
フィード**9977c46c8d03**（11月19日取得、有効期間2026年5月15日〜2027年3月31日）、基準**aa62bad080cb…**の
**16件＝8/7/1**です。Gitのそのコミットだけでテストしたアプリを再現できるという主張ではありません。

**独立した再現（M7）：** READMEによる構築を済ませた既報のチーム外参加者がデモ全体を再実行した、とAlexがTakaからの確認を報告しました。
さらに**ボストン時間03:36:52.851**に、11月19日の保存済みフィード、基準**8/7/1**、削減シナリオの
**改善0・悪化2・不変13・未解決1**、土曜追加の**1/0/14/1**について、Alexは「同じデータ版で、すべての結果が一致」と明示しました。
この確認により、以前確認待ちだった再現の項目を閉じます。Takaは進行役で、独立した参加者として数えません。
その実行の正確なコミット・OS・時間・支援の詳細は未提供です。ローカルの3人の環境を、その人の実行環境と決めつけません。

**根拠の確認と残す使いやすさの指摘：** 画像では通院の時刻・運賃に整合があり、小グループの非表示は予定どおり
**表示0件・非表示66群**です。定型説明には不確実性と引用がありますが、AIが定型文に切り替わった理由は画像だけでは分かりません。
別にIDEに示されたローカルの出力4ファイルを読み、両シナリオの件数と、地域別・複合集計の**120/0**と**0/66**が一致することを確認しました。
1行でもJSONは有効です。これらは補助的なローカルの証拠で、独立した参加者のファイルや、全テスターの全操作の証明ではありません。

担当者の理解しやすさ、地図・件数の視認性、非表示グループと定型説明の案内、出力の読みやすさを、優先順位を決めるための意見として保持します。
架空データの表記削除、地図・人口流動統計・画面統合・シナリオ作成の依頼文は提案であり、採用した変更ではありません。
主に定型文だったため、このセッションを実AIの新しい根拠とはせず、人が確認した別の20問評価を引き続きAIの根拠とします。
最終動画・提出と、合意した場合の使いやすさの仕上げは残ります。全意見が解決済みとはしません。
この確認ではエンジン・実AI・ソフトウェアテストを新しく実行していません。

### ローカルサーバーの復旧 — 2026年12月1日

接続拒否の報告後、準備済みデモを再起動し、その後に起きたブラウザーのアイドル接続による停止を2秒のソケットI/Oタイムアウトで修正しました。
**ローカルサーバーの回帰テスト4件が合格**、**既存Webテスト7件が合格**。対象を絞った検査で、新しい全テスト実行ではありません。
再起動後、localhostと127.0.0.1による連続3回のHTTP確認でログイン画面がHTTP 200を返しました。
既存のデータ版とアカウントを使いました。この修正による実AI要求や人のテスターの結果は追加していません。

### 最終デモの合格条件 — 2026年11月29日

**ボストン時間15:59:59.715**に、記録済みの根拠を提案の条件と照合しました。
Alexが指定した表現を用い、**ボストン時間16:20:32.981**にアクセス制御の文言を更新しました。
根拠の確認であり、新しいエンジン実行・ソフトウェアテスト・実AI評価ではありません。

| 確認 | 現在の評価 | 根拠と範囲 |
|---|---|---|
| 経路判定の正しさ | **記録したケースと期待値の項目について合格。** | 人が確認した21件＝開発16件＋未見5件。記録した期待値と一致し、未見ケースの初回実行は状態5/5、凍結した理由コード4/4が一致。ax-001は状態のみを凍結。 |
| シナリオの整合性 | **合意済み2シナリオについて合格。** | 入力を固定し基準を保った反復比較と実際の出力ファイルが一致。削減は改善0・悪化2・変化なし13・判定不能1、土曜追加は1・0・14・1。人が事前に確定したラベルは各6件で、16件すべてを独立に手で確認したとは言わない。 |
| AIの信頼性 | **人が確認した20問の受入集合について合格。** | [正しい20・捏造0・不足0・誤り0](../evals/results/r8-final-human-review-20261129.json)で引用と不明点を示す。選択した19回答は2段階で完了した評価、1回答は別に修正・承認したp15。最新指示で全20問を新しく実行したものではなく、確認時の表現の指摘も保持。 |
| アクセス制御 | **実装済みの授業版の範囲で合格。** | 実装済みUI/APIの検査は私的記録・役割・シナリオ権限を対象とします。AI操作ツールをODPTの範囲に含めるかは引き続き検討中のため、その検査は現在、授業プロジェクトでは対象外です。 |
| 使いやすさと再現性 | **未完了。** | 代理利用者3人のセッションは進行中との報告。チーム外の学生のREADMEによる構築は完了と報告されたが、保存したデータ版の基準と両シナリオの再現は確認待ち。 |

実装に関する4項目は**明記した授業版の範囲と記録済みの根拠において合格**です。
以下の日付付き根拠は保持します。AI操作ツールの部分は合格した検査ではなく、明示的な対象外です。

### AIの信頼性：人の確認が完了 — 2026年11月29日

**人が確認した受入対象の回答集合について、授業の20問の条件は合格です。** Alexは**ボストン時間15:52:47.197**に
**「p16 approved」**と明示し、D-47の確認を完了しました。
[受入確認の索引](../evals/results/r8-final-human-review-20261129.json)は**正しい20・捏造0・不足0・誤り0・未採点0**です。
選んだ20件はすべて引用と不確実性を含むAI回答です。p04・p05・p07・p09・p12・p17などの軽微な表現・有用性の指摘は保持します。

根拠は、2段階で完了した評価と、別に承認した修正後のp15を、記録された複数の指示の版にまたがって組み合わせたものです。
**最新コードで全20問を新たに一括実行した評価ではありません。**
[元の回答の確認記録](../evals/results/r8-final-completed-20261129-114314-human-reviewed.json)は**正しい19・未採点1**で、
受入対象から外した元のp15を残します。修正版の採点は独立した[p15確認記録](../evals/results/r8-p15-live-20261129-151612-human-reviewed.json)にあります。
元の回答と、11月25日の過去評価の**正しい19・不足1**は変更しません。

完了したのはAI回答の確認だけです。代理利用者の結果、同一データでの再現全体（M7）、最終動画の作業は残っています。
新たなテスト実行やODPT向け代替時刻表探索の承認は追加しません。

### p17〜p20を人が承認 — 2026年11月29日

**この時点では19問が承認済みで、未承認はp16だけでした。** Alexは**ボストン時間15:46:29.896**に
**「ok p17 to 20 approved」**と明示しました。[受入確認の索引](../evals/results/r8-final-human-review-20261129.json)は、
この時点で別に承認した修正後のp15を選び、**正しい19・確認待ち1**を記録しました。
[元の回答に対応する人の確認記録](../evals/results/r8-final-completed-20261129-114314-human-reviewed.json)は
当時**正しい18・未採点2**で、未採点は元のp15とp16でした。この承認にp16は含まれませんでした。
元の回答は不変です。この段階ではD-47の確定にp16の明示的な承認が必要で、その後の承認を上に記録しています。

### 修正したp15を人が承認 — 2026年11月29日

**この時点では15問の回答が承認済みで、p16〜p20は確認待ちでした。** Alexは**ボストン時間15:28:22.486**に
**「Yes」**と答え、15:16:12開始の独立した実AI確認で得た新しいp15を承認しました。
その[人の確認用派生記録](../evals/results/r8-p15-live-20261129-151612-human-reviewed.json)は**正しい1件**です。
この時点の[受入確認の索引](../evals/results/r8-final-human-review-20261129.json)には元の承認済みp01〜p14、
新しく承認したp15、確認待ちの元のp16〜p20と、それぞれの出典記録・来歴を示しました。受入対象には修正後のp15を明示して選びます。
これは新しい全20問の実行ではありません。

元の完了記録に対応する人の確認記録は、この時点で**正しい14・未採点6**でした。元のp15は意図的に未承認として残しました。
元の回答は不変です。追加したのは人の採点1件であり、実AI実行とテスト結果の対象範囲は変えていません。
その後のp17〜p20の承認は上に記録しています。

### p15の不明点の修正 — 2026年11月29日

Alexは**ボストン時間15:10:58.977**に元のp11〜p14を承認し、p15を実際に修正するよう依頼しました。
元のp15の件数と行程への影響は渡した比較に一致しますが、外出の日付がないという記述は広すぎます。
hc-002の日付はありませんが、hc-004・hc-005・tc-002の日付は理由の文に含まれています。
修正では、不足情報の主張を該当する外出に限定し、渡した理由の文も根拠として扱います。担当者向けの指示にこの確認と、
シナリオ名や内部IDから不足する日付を推測しない規則を適用しました。元のp15は**未承認**で、変更していません。
行程計算・検証条件・定型文の動作も変えていません。

[別のp15実AI再試行](../evals/results/r8-p15-live-20261129-151612.json)を**ボストン時間15:16:12〜15:16:37**に実施し、
AI回答1件を表示、破棄・定型文・フラグは0件でした。不明点は**「DATAにはhc-002の移動日や曜日が示されていない」**と限定され、
渡したhc-005の日付と判定不能の扱い、**改善1・悪化0・変化なし14・判定不能1**、行程・運賃の事実を保持しています。
内容確認では新しい回答を正しいと提案し、その後Alexが**ボストン時間15:28:22.486**に承認しました。
正式な採点は上記の独立した人の確認用派生記録に残し、実AIの元記録の採点は空欄のまま保持します。

実際の送信内容と出力を別に保持します。再試行は元のAI回答を手で書き換えず、完了した20問記録の行も差し替えず、新しい全問評価とも数えません。
元のp15と新しい回答は別の根拠で、15:28:22.486の承認時点では元の回答の確認記録は**正しい14・未採点6**でした。

最後の指示編集後、**説明・評価テスト73件が11.04秒で成功**しました。
[最初の対象を絞った実行](../evals/results/r8-p15-live-20261129-151439.json)はAPI接続エラーとなり、モデルの返答はなく既存の定型要約を表示しました。
この記録を保持し、AI回答が修正された根拠とは数えません。上記の成功した再試行は別の記録です。稼働中のサーバーは再起動しておらず、
テスターが使っていない時に修正後の指示を読み込みます。

### 翌日確認と説明表現 — 2026年11月29日

Alexは**ボストン時間13:43:40.400**にp06・p08・p10の変更を依頼し、**13:46:21.338**に日付付きの
**Check next day**ボタンを選びました。住民の結果画面から、他の入力をすべて保ったまま選択した外出日の翌日を計算できます。
対象日を示したボタンのクリックで、既存の住民向け計算フローへの明示確認とします。AIの呼び出しや自動保存はしません。
D-52にAlexの選択を記録しました。Takaの確認は未記録なので、両者の確認を要する台帳の項目は未決のままです。

p06の元のtc-002入力について、**2026-11-24**への独立した読み取り専用計算は**公表時刻表上成立**です。
目的地**08:33**着、予約・活動**09:00〜10:30**、**13:00**の締切前の**12:13**帰宅です。
これは新しい計算結果であり、11月23日を説明したp06の記録の書き換えではありません。人が確認したケースや未見ケースの件数にも加えません。

住民AIの指示では、タクシー情報がないことを**このバージョンにはまだ含まれていない**と表現し、利用可能性や将来の対応を約束しません。
担当者の比較説明の冒頭では、**住民数・利用者数を含まない少数の参照外出**と表現します。
シナリオ画面では別に架空の実演データと明示し、由来を尋ねられたAIもその事実を説明します。

検証は、新規の翌日確認8ケースを含む**翌日・画面・セキュリティ・統合テスト35件が成功**、表現編集後の
**説明・評価テスト73件が成功**です。独立した[2問の実AI確認](../evals/results/r8-wording-live-20261129-140100.json)では
p08とp10がAI回答として表示され、定型文・破棄・フラグは0件でした。内容確認案は依頼どおりの表現で両方とも正しいですが、
人の採点欄は未設定です。これは修正後の指示の確認であり、全20問の再実行ではありません。

機能の作業では、完了済み20回答とその時点の人の採点を保持しました。機能の依頼は採点承認とは扱いませんでした。
その後Alexは、下に記録したとおり、ボストン時間14:32:53.621に元のp06〜p10を別途承認しました。
新しいボタンと指示を読み込むには、テスターが使っていない時にローカルサーバーを再起動します。今回の作業では稼働中のサーバーを中断していません。

### 予算中断からの継続と人の確認 — 2026年11月29日

**承認済み20問の実AI回答が、2段階でそろいました。** Alexは11:29:42.939に予算更新を報告し、11:31:28.299に残る5問だけの継続を依頼しました。
[継続](../evals/results/r8-budget-continuation-20261129-114314.json)はボストン時間11:43:14〜11:45:05にp16〜p20を実行。
コード・モデル・質問・送信内容は完全に同じで、AI回答5件、破棄・定型文・フラグは0件でした。
この継続で製品コード・認証情報・予算設定は変更していません。

[完了記録](../evals/results/r8-final-completed-20261129-114314.json)は元のp01〜p15をそのまま保ち、両ファイルとハッシュ、各行の出典を示します。
**予算中断からの継続であり、新しい一括実行ではありません。** 中断時の記録と予算エラーも変更せず保持しています。

以前の内容確認案は**正しい20・捏造0・不足0・誤り0**で、全20件がAI回答として表示されました。元の提案と表現の指摘は
[確認資料](../evals/results/r8-final-completed-20261129-114314-review.html)に残しています。
その後、人の確認でp15の「日付がない」という広すぎる記述を指摘し、上記のとおり修正を依頼しました。
Alexは原文と英訳、表現の指摘を確認し、**ボストン時間13:11:39.359にp01〜p05を正しいと承認**しました。
続いてAlexは英訳と不明点・表現の指摘を確認し、**ボストン時間14:32:53.621に元のp06〜p10を正しいと承認**しました。
これは別に行った新しいp08・p10の表現確認への採点ではありません。
[人の確認記録](../evals/results/r8-final-completed-20261129-114314-human-reviewed.json)は、Alexが**ボストン時間15:10:58.977に元のp11〜p14を承認**したことで、
その時点で**正しい14・未採点6**となりました。同じメッセージはp15の変更依頼であり、その回答の承認ではありません。
当時は元のp15〜p20が未採点でした。別に修正したp15と元のp17〜p20への後の承認は上に記録しています。
これらの承認と確認時の指摘を保持しています。元の評価と日付付きAI確認案は変更していません。
15:46の段階ではp16だけが承認待ちで、上記の15:52:47.197の承認でD-47の確認が完了しました。
過去の正しい19・不足1の結果は不変。以前のテスト73件は、この継続時の変更していないコードハッシュへの結果であり、継続時に再実行したものではありません。
以前の指示編集前に起動したサーバーは再起動が必要ですが、テスターのセッションは中断していません。

### 以前のAI再確認 — 2026年11月29日04:28〜04:51

**04:28〜04:51の時点では、過去の限定付き合格は完全な合格になっていませんでした。** 元のp16は、[独立した試行](../evals/results/r8-p16-live-20261129-042840.json)と
その後の実AIが全問に応答した2回の実行で、代替時刻表は評価されていないことを明確にし、渡された削減案の影響だけを説明しました。
これは意味内容の確認案であり、人の採点ではありません。

承認済みの質問集合は変えず、期待値と人の確認メモはAIに送りませんでした。同じ開発16件と保存済みの基準を使い、未見ケースは再実行していません。
以下は11月29日のボストン時間です。各実行を別々に保存し、成功した答えを別の実行へ差し込んでいません。

| 開始時刻 | 技術的な結果 | 確認案・残る不足 |
|---|---|---|
| [04:32:36](../evals/results/r8-final-live-20261129-043236.json) | AI回答20件を表示。 | p01とp14の不明点に矛盾があり、指示を明確化。コードが受理しただけで合格にはしない。 |
| [04:41:42](../evals/results/r8-final-live-20261129-044142.json) | AI回答19件を表示し、p06は不正な引用で破棄。 | 確認案は正しい19・不足1。p06の安全な定型表示には日付に応じた説明が足りず、完全な引用パスの指示を追加。p16自体は正しく回答。 |
| [04:48:08](../evals/results/r8-final-live-20261129-044808.json) | AI回答15件を表示し、p16〜p20はプロバイダーのエラーで定型文。 | Parleyが**HTTP 402 / BUDGET_EXCEEDED：このAPIキーの月額予算上限**を報告。確認案は正しい15・質問への回答不足5。p06は有効な引用で正しく表示。p16はモデルの応答自体が返っておらず、その答えの退行を示すものではない。 |

最終の指示修正後、**説明・評価のテスト73件が通過（14.31秒）**。不明点、理由の範囲、運賃比較、集計と参照の区別、完全な引用パスを明記し、
経路計算や受け入れ済みの定型文は変えていません。観測した問題への指示であり、将来の文章すべての正しさは証明しません。
元の**正しい19・不足1・捏造0・誤り0**の記録は不変。この時点では新しい正式な`grade`はすべて`null`でした。
[日付付き確認資料](../evals/results/r8-final-live-20261129-044808-review.html)に実際の表示、英語要約、AIの採点案がありますが、人の承認ではありません。

上の予算中断は、その後の5問の継続で解消しました。その段階では人による20回答の確認が必要で、上にその完了を記録しています。
元の各段階の記録は保持しています。

### 人による検証の更新 — 2026年11月29日

Alexが**ボストン時間04:18:16.074**に報告し、**04:18:56.323**と**04:20:09.845**に補足しました。
利用者からの報告として記録します。今回のダウンロード・構築は、以前Takaが自分の作業環境で行った確認とは別です。

| 項目 | 今の状態 | 次に記録する根拠 |
|---|---|---|
| 代理利用者3人の確認 | **進行中。** Alexが3人のセッションを進めており、個別のA〜Eの結果はまだ報告されていません。 | [手順](units/midpoint-workspaces.md#proxy-user-sessions-and-independent-reproduction)に従い、匿名IDごとに完了・未完了、支援、問題、再試行を記録します。 |
| チーム外の人によるREADMEからのダウンロードと構築 | **Alexの報告では完了。** 実施者はチーム外の人で、Takaが進行したとAlexが明示的に確認しました。 | 入手できた時点で匿名の実行情報を記録し、Taka本人が独立確認を行ったとは記しません。 |
| 同じデータ版での結果再現全体（M7） | **確認待ち。** その人が保存済みのデータ版でデモを実行し、16件の基準と両シナリオを再現したかは、AlexがTakaに確認する必要があります。構築完了だけでは結果の再現を確認できません。 | 同じ監査済みフィードで、基準の**成立8・不成立7・判定不能1**、削減の**改善0・悪化2・不変13・未解決1**、土曜追加の**1/0/14/1**を確認します。実行したコミット・フィードの識別と支援も記録します。 |
| 使いやすさと再現性を合わせた条件 | **進行中で、全体としては未達。** チーム外の構築は報告済みですが、3人の使いやすさの結果と同一データによる結果再現の確認が残っています。 | その結果を記録してから完了とし、合意済みのM7の定義は変えません。 |

授業の最終では**合意済みの2シナリオ（D-44）**を維持します。Alexは代替時刻表の作業を今追加せず、
既存の人による確認と動画を終える方針に同意しました。変更の自動探索は未決のODPT案（D-32）のままで、
その機能を承認・実装したものではありません。経路の正しさ・シナリオの整合性・アクセス制御は11/28の結論を維持し、
AIの信頼性は上の11/29の再確認で更新します。

### 最終デモの合格条件 — 2026年11月28日

**2026年11月28日（ボストン）時点**で、チェックアウト済みの`main`コミット`8399fca`と以下の記録を照合しました。
提示された提案スライドの5条件についての現状評価です。新たなテスト実行、過去のAI評価の再採点、
合意した条件の変更ではありません。

| 確認項目 | 提案した合格条件 | 11/28の状態 | 根拠と限定 |
|---|---|---|---|
| 経路判定の正しさ | 手作業で確認した20〜30件が一致し、未見の一部を含む。 | **記録したケースと期待値の項目について合格。** | **21件＝開発16件＋未見5件。** 開発用ファイルに人の確認記録があり、Alexが11/27にtc-005〜011を完了。Takaが未見の期待値を初回実行前に確認し、5件とも一致しました。[参照の確認](units/midpoint-reference-checks.md)、[未見の確認](../heldout/manifest.json)、[初回結果](../heldout/first-run-20261127-1527.json)。あらゆる外出の正しさを証明するものではなく、ax-001で凍結した期待値は状態だけです。 |
| シナリオの整合性 | 再現できる変更前後の結果に、悪化する外出も含む。 | **合意した2シナリオについて合格。** | 固定した16件の基準で、11:35のKS便を削ると**改善0・悪化2・不変13・未解決1**（悪化hc-001、tc-001）。平日18:05のKS便を土曜に加えると**1/0/14/1**（改善hc-002）。繰り返した比較と出力が一致し、元の入力、保存済み基準、元の時刻表は不変でした。[契約と検査](units/r6-scenario-comparison.md)。凍結した人のシナリオラベルは各6件で、16件すべてを人が独立に確認したとは言いません。 |
| AIの信頼性 | 20問で重要な事実の捏造がゼロ、引用または明示的な不確実性がある。 | **限定付きの合格：過去の評価と、別途修正・受入れ済みの定型文を合わせた根拠。** | [過去20問](../evals/results/r8-20261125-1128.json)の表示回答は**正しい19・不足1・捏造0・誤り0**のままです。AI回答19件には引用と不確実性があります。不足のp16は旧定型文で、修正版は質問への回答が未確認である旨、引用、不確実性を明示します。新規回帰12件と[別の再生記録](../evals/results/r8-p16-fallback-replay-20261127-164143.json)で修正を確認し、Alexが11/27に受け入れました。過去の採点を保って両方を報告し、**20/20正解や修正後の20問再評価とは言いません。** 再生の各行の採点は未設定で、全文章の正しさを証明する検査でもありません。 |
| アクセス制御 | UI・API・AIツールから他人の私的データと無権限のシナリオ変更を防ぐ。 | **実装したUI/APIについて限定付きの合格。AIツール部分は対象外。** | 役割、保存記録の所有者、担当者限定の操作、CSRFを[画面](../tests/test_midpoint_web.py)、[画面統合](../tests/test_integrated_workspaces.py)、[アクセス](../tests/test_access.py)、[Webセキュリティ](../tests/test_web_security.py)で検査。Alexも住民から`/planner`を直接開いた際のForbiddenを確認しました。AIには操作ツールがないので、その権限テストが通過したとは言いません。 |
| 使いやすさと再現性 | 代理利用者3人が中核タスクを完了し、別の学生が同じデータ版から記載のデモを動かせる。 | **未完了。この条件はまだ満たしていません。** | 3人は確保済みですが、T1/T2/T3の完了結果は未報告です。各自が住民・担当者のA〜Eを試し、支援と障害を区別して記録します。Takaがチーム外の学生による新規clone・同一データ版の再現を進行します。11/27に自分の既存macOS作業環境で成功したことは補助的な根拠ですが、現行のM7を満たしません。M7の数え方を変える議題は未決です。[人による確認手順](units/midpoint-workspaces.md#proxy-user-sessions-and-independent-reproduction)。 |

**次に集める根拠：** Alexが3人それぞれのセッションと、障害修正後に再試行した場合の結果を記録します。
Takaはチーム外の学生の新規構築と結果再現を進行し、記録します。実際の結果はこの「今の状態」に置きます。
人の確保、開発者のリハーサル、AIによる構築確認を人による条件の完了には数えません。
上の限定付きAI評価は、新たな実AI評価を必須にするものではありません。

記録済みのソフトウェア全テストは11/27の**322件通過・スキップなし**で、その後の指示文のみの変更で
**説明・評価73件**も通過しました。手作業の外出ケース数とは別で、テスト数は重複するため合計しません。
約3分半の最終録画と提出・アクセスの準備は、上の5条件とは別の残る提出物です。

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

### 2026-11-29 04:20:09.845 — 人による確認の報告と確認範囲を記録

- **問い：** Alexが代理利用者とREADME構築の進捗を報告し、その後、構築した人と確認待ちの内容を明らかにした。
- **手順：** 報告されたダウンロード・構築とデモ結果の再現を区別し、観察と残る根拠は「今の状態」だけに記録する。
- **範囲：** 授業の合意済み2シナリオと現行のM7を維持し、自動探索の提案は未決のまま。新機能、合格条件、設計判断は導入しない。
- **本文変更：** 両言語の11/29の更新を追加し、M7の議題の参照先を修正。11/28の評価と以前の経緯は残す。

### 2026-11-28 21:16:17.193 — 最終デモの5つの合格条件を確認

- **問い：** 提案の5つの合格条件を評価し、11/28の現状として追加するようAlexが求めた。
- **手順：** ケース、シナリオ、AI、権限、人による確認の既存記録を照合し、限定を各主張のそばに記した両言語の評価を「今の状態」に置く。
- **範囲：** 既存条件に対する根拠の整理であり、要件変更、人の未報告の確認の完了扱い、過去の評価の再採点ではない。新しい設計判断はない。
- **本文変更：** 日付付きの評価と次に集める根拠を追加し、以前の日付付き記録と未決の議題を残す。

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
