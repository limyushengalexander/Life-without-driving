# Unit: midpoint workspaces, access and baseline

Current contract: midpoint workflow plus the D-42/D-43 input extensions, D-50 screen integration, D-52 next-day check, D-53/D-54 planner presentation and bounded what-if controls, D-55 interface wording, D-56 combined map, D-57 second-round layout/name refinements, and D-58 purpose/explicit local reporting. Related requirements: R2–R9 and the local R16 variant; accounts cross both workspaces. Approval records are in the build brief's decision register; validation status belongs in plan.md.
Reference evidence and the feed audit are in [midpoint-reference-checks.md](midpoint-reference-checks.md).

## Input and output

The frozen midpoint contract is version `1` in `engine/inputs.py`: `outing_id`, a `YYYY-MM-DD` service date,
`origin`, one `destinations` item containing `stop` and `activity_min`, `earliest_departure`, `return_deadline`,
`walk_home_min`, `walk_dest_min`, and `max_transfers`. Times are `HH:MM` on the same Japan-local day. Activity
is 1–1440 whole minutes; each supplied walking duration is 0–240 whole minutes. The form offers 0/5/10/15
minutes per end. Missing walking values default to zero explicitly; missing timetable data does not.
The form offers zero or one transfer each way (D-42), an optional destination `appointment` and optional `budget_yen` (D-43). Blank appointment/budget fields are omitted; a zero budget remains zero. Unknown stops and dates outside the feed reach the engine
and return `unable_to_determine`. Invalid structure, dates or negative durations are validation errors.

D-58 adds optional top-level `purpose`: `hospital`, `shopping`, `office`, `leisure`, `other`, `unspecified`.
The resident dropdown displays Prefer not to say for `unspecified`. Omitted older inputs remain valid; a supplied
purpose is validated and retained through review, next-day calculation and private save. It does not alter routing.

Walking durations are assumptions, used in both directions, not calculated distances or verified paths.
The accepted extensions preserve midpoint fields. Fixed appointments, one transfer per direction and published fares/budget use the existing engine; checked street walking is outside this contract. Unrecognized or misspelled condition fields are rejected rather than ignored.
Explicit reference metadata containers are retained alongside fixture inputs and never used as calculated answers.

The engine returns one of the three existing outcomes with a reason, outward/activity/return details and
assumptions. Web and prepared-baseline results attach `data`: source URL, licence, retrieval timestamp,
service validity, feed ID/version and SHA-256. The core engine remains independent of storage.

## Resident and planner workflow

1. A fictional resident signs in, selects stops, outing conditions and optional purpose, and reviews a confirmation page.
2. Confirmation is bound to the input with a session-specific signature. Changing conditions requires review
   again. Calculation calls the existing engine; saving recomputes and stores the server's result.
3. The resident can list and reopen only that account's saved fictional outings. Separately, **Share with planner**
   offers a preview and explicit submission of coarse report fields. Private saves never create reports.
4. A planner opens **Analytics** (`/planner`), with **Reference outings** and **Area patterns** on the same page.
   The reference section shows the separately prepared baseline, counts and geographic context. Individual
   outings, their filters and journey details are expandable. Area patterns defaults to resident-shared checks
   for the selected feed; its source selector also offers the separate generated sample dataset.
5. **Timetable changes** (`/planner/scenarios`) compares either prepared scenarios or one planner-defined change.
   **Find options** (`/planner/options`) ranks a bounded set of code-calculated comparisons. Neither changes
   private resident records, the saved baseline or the published timetable.

The resident result offers **Check next day — YYYY-MM-DD** (D-52). Its target is the selected outing date
plus one calendar day, not the day after the current clock date. The exact date is visible before the click;
clicking confirms that target and calculates through the existing resident handler. All other form inputs
are preserved, including omitted optional values, a zero budget and accepted walking durations outside the
dropdown choices. A fresh signature binds the target outing to the session and feed; the regular sign-in,
resident-role, CSRF and confirmation-signature checks still apply. This action calls no AI, does not autosave
or change a saved outing, and does not change the planner baseline. Saving the new result requires a separate
explicit save. A target outside the feed's validity returns `unable_to_determine`, not no service. At
`9999-12-31`, the button is omitted with a note that no next-day check is available; the current result remains.

`scripts/prepare_demo.py` validates and calculates the outing files through the same engine. The data layer
stores a snapshot identified by a content hash of contract version, full feed provenance, inputs and results.
Reading a planner page never recomputes or changes the saved reference snapshot. Grouped checks can be calculated
for their selected grouping, and explicit comparison requests calculate separate after-results. An identical preparation returns the same snapshot;
changed content creates another snapshot and preserves previous versions. A resident save never changes
this baseline. Grouped resident submissions (R9) and timetable scenarios (R6) are separate units.

### Explicit resident reporting (D-58)

The result's report preview shows origin area, selected purpose, earliest-departure time band, computed outcome
and timetable identity. It states that the planner sees groups of at least five, with no account identity,
exact stops, outing date or full journey. The resident's submit action requires the current session, resident
role, CSRF and the unchanged confirmation signature. The server calculates the outcome, never trusts a posted
status and never sends a report to the city. Unknown outcomes remain unknown.

Only the data layer writes the separate report table. It keeps coarse fields and feed identity plus an internal
owner/digest for duplicate protection; it does not retain raw outing inputs in that table. The same account,
checked inputs and feed count once. Area mapping uses the existing explicit origin-stop lists; other origins
are unassigned. A read of an older store without this table returns empty groups without creating storage.
Reporting neither creates a private save nor changes the baseline, sample set or scenario/option calculations.
The ODPT public no-store report preview remains a separate open proposal. Full data contract: [R9 unit](r9-grouped-checks.md).

## Interface wording and provenance (D-55)

The visible interface uses ordinary task language rather than repeating class, demo or fictional labels.
The fixed comparison set is **Reference outings**; generated records are **sample checks**. Generated statistics
carry a small **Sample data** label beside them, without a global demo footer. Navigation, forms, result copy
and AI explanations use these neutral terms consistently. If asked about origin, AI must say that the sample
records were generated; it must not present them as observed resident demand.

This change concerns presentation. The generated dataset, real timetable and dated official city context remain
distinct. Evidence downloads and source details retain their origin, hashes and scope. Calculations, baseline
immutability, authentication, permissions and private saved-outing ownership are unchanged. Setup script names
and historical evidence retain their original wording; a production-style interface does not imply deployment
or validation as a production service.

**Second-round refinements (D-57).** Remove the planner hero's redundant shortcut row and the two prepared
scenario-purpose cards; retain the main navigation, reference and grouped sections, and scenario selectors and
actions. Use green action buttons consistently, including evidence downloads, sign-out and map zoom controls.
Place Annaka's official context last in the main page, after the explanation, exports and version/source details.
Area patterns keeps a compact sample/checks-not-residents label, shown/hidden counts and k=5 meaning; longer
percentage and suppression explanations are available in collapsed details.

With `--romaji`, supported names retain their original Japanese alongside the same Roman-letter reading across
resident saved lists, planner selectors, comparison/option rows, group names and AI/fixed explanations. Repeated
formatting must not duplicate a reading. Readings come from available source kana or supported name mappings,
not an invented English meaning; names without a supported reading remain original. The six exact app area
labels use prefix readings from named GTFS stops only when the full source kana matches the configured mapping;
these are display readings, not official translated district names. OSM raster tile labels are provider text and
are not relabelled. Presentation formatting
does not rewrite input identifiers, stored records, calculation evidence or JSON exports, and changes no access rule.

| App area label | Required GTFS stop and exact source kana | Derived reading |
|---|---|---|
| 秋間 | 秋間公民館前 = あきまこうみんかんまえ | あきま |
| みのりが丘 | みのりが丘３番街 = みのりがおか３ばんがい | みのりがおか |
| 遠丸・城下 | 遠丸団地 = とおまるだんち **and** 城下橋 = じょうかばし | とおまる・じょうか |
| 原市 | 原市小前 = はらいちしょうまえ | はらいち |
| 磯部 | 磯部駅 = いそべえき | いそべ |
| 松井田 | 松井田四つ角 = まついだよつかど | まついだ |

Missing or mismatched source readings produce no derived mapping; existing reading keys are preserved.

## Access and local operation

`scripts/setup_demo.py` creates `resident-a`, `resident-b` and `planner`, with unique random passwords in
the ignored `secrets/demo-accounts.txt`. Passwords use salted PBKDF2-SHA256. Random sessions expire after
eight hours; only token hashes are stored. Five failed logins in five minutes throttle that username.
Cookies are HttpOnly and SameSite=Strict (Secure when served with HTTPS). Forms and state-changing API
requests require CSRF tokens; logout invalidates the server session.

Roles come from the server session, never a client field. The server restricts resident/planner routes and
APIs. Saved-record queries include the current owner. Wrong-role requests return 403; another resident's
saved record returns 404. Anonymous API calls return 401. Explanation routes enforce the same server-side
role and CSRF boundaries before passing prepared evidence to R8. The current explanation client has no action
tools or tool-execution loop: UI/API authorization tests must not be described as AI-tool permission tests.
This is a localhost class demo with fictional data, not an externally deployed account service.

The local WSGI server in `scripts/serve.py` processes requests serially and binds only to `127.0.0.1`.
Its request handler uses a two-second socket I/O timeout and closes timed-out connections quietly, so a
browser connection that sends no request or incomplete headers cannot block later requests indefinitely.
This is not a two-second limit on application calculations or AI calls. `tests/test_local_server.py` uses
isolated loopback connections to check ordinary requests, idle connections, incomplete headers and slow
application processing. Restarting the prepared demo requires only the server command.

## Map and source contract

The combined map and its SVG fallback use the selected feed's real stop coordinates and published GTFS shapes. If a feed has
no complete shape, stop-to-stop schematic lines are labelled as such. Missing coordinates are omitted,
never replaced with zero. A stop name uses a representative published pole; it is not a home location or
a walking connection. The planner overview uses **neutral stop dots**, route labels and a route-colour legend;
it has no works/fails origin markers or outcome legend. Hovering or keyboard-focusing a stop reveals its name.
Outcome counts and individual reasons remain in the reference section. Filtering reference rows does not remove
this geographic context. Published route geometry spans service days; it does not show a selected journey or
claim that every route runs for every case. The SVG renderer retains its legacy outcome-marker mode for callers
that explicitly use that presentation; Analytics and its fallback use neutral route/stop context.

The selected source is Annaka City's four-route An-bus GTFS, CC BY 4.0. The Nov 19 snapshot has feed ID
`9977c46c8d03`, valid 2026-05-15 through 2027-03-31. Its full hash, retrieval timestamp, official PDF
cross-check and revision-label discrepancy are recorded in the reference audit. Coverage excludes the
Annaka Station–City Hall and Usui lines, and does not assess Anna-car.

**Routes, stops and streets share one map (D-56).** Locally served [Leaflet 1.9.4](https://leafletjs.com/reference-1.9.4.html)
overlays GTFS route polylines and neutral stop markers on OpenStreetMap street tiles. Both layers use Leaflet's
EPSG:3857 view, so pan and zoom keep them aligned. **Reset map view** restores the initial extent. Initial bounds come from usable public coordinates; missing
coordinates are omitted, never replaced by zero or an unrelated default place. The [versioned Leaflet source](https://github.com/Leaflet/Leaflet/tree/v1.9.4)
is vendored in `src/lwd/web/static/vendor/leaflet/` with its BSD 2-Clause licence; JavaScript and CSS are served locally rather than from a CDN.

Street tiles require internet access. A failed tile layer leaves the local route/stop vectors visible; a
coordinate-based SVG remains available if JavaScript cannot run. This fallback is a diagram, not cached street
imagery. The map contains no selected trips, outcome markers or private outing data, and neither layer verifies
walking paths or changes audited transport data. External requests contain the viewed public tile coordinates
and normal browser headers, not private outing inputs or result records.

Keep [OpenStreetMap attribution](https://www.openstreetmap.org/copyright) visible. Follow the [tile usage policy](https://operations.osmfoundation.org/policies/tiles/):
use the HTTPS tile endpoint, ordinary browser caching and a valid browser Referer. Load tiles for the viewed map;
do not bulk-download or prefetch them for offline use. Do not store basemap imagery in the project database.

## Public city context (D-54)

At the bottom of Analytics, after explanations, exports and version/source details, four dated facts from
`data/context/annaka.json` are displayed and validated by the data layer: Annaka's
2020 population, residents aged 65 or older, residents working/studying outside the city, and people coming
into the city for work/study. Every card retains its year, units, source and limiting note. Missing numeric
values display **Unknown**; a recorded zero remains zero. Official citywide facts are separate from fictional
checks, reference outings and private records. They are not 2026 population estimates, bus passengers, daily
trip counts or estimates of residents helped by a timetable change. Neither this context nor the street map
is an input to the journey calculation or bounded ranking.

Sources are the 2020 Census figures reproduced in Annaka City's
[Fourth Gender Equality Plan, printed p. 5](https://www.city.annaka.lg.jp/uploaded/attachment/10798.pdf#page=10)
and [Urban Planning Master Plan, printed p. 11](https://www.city.annaka.lg.jp/uploaded/attachment/17073.pdf#page=11).
The JSON retains publisher, source links and attribution. Only a small factual summary is included; no open
licence is asserted for the source PDFs, and the [city's copyright notice](https://www.city.annaka.lg.jp/site/userguide/6997.html)
is linked. Source text, charts and PDFs are not copied into these cards.

## Verification

Tests cover validation; source metadata and missing coordinates; immutable snapshots; shape/schematic
map output; sessions, expiry, forged tokens, CSRF, role restrictions and saved-record ownership; and the
full confirm → calculate → save → planner read path. Real-feed reference checks cover the five documented
outings in the [reference unit](midpoint-reference-checks.md). None of these five is claimed as held out. See README for the reproducible run commands.

## Integrated screens and evidence (D-44–D-50, D-53/D-54)

Planner scenarios use the stored baseline’s inputs and before-results, apply the selected prepared or allowed custom change to
an in-memory timetable copy, and compute after-results. POSTs carry the baseline ID; a changed baseline requires
reloading. The four labels retain the R6 engine meaning. Downloads are JSON containing the baseline ID, contract,
feed provenance, fixed inputs, scenario definition and hash, and complete before/after results. Downloads use
indented JSON. The screen shows all four counts with shares over the complete reference set, including unresolved
outings; worsening remains prominent. Expandable records show the reason and journey before and after a change.

The R9 screen has separate resident-shared and generated-sample sources, each with k=5. Reports are filtered to
the selected feed ID/hash; the generated source retains its source hash. Exports identify the source and feed,
shown groups and hidden-group count, never suppressed groups, raw reports or owner identifiers. Private saves
do not update either source. Group selectors permit the existing dimension combinations and preserve source.
Analytics includes this view under **Area patterns**; `/planner/groups` remains a direct grouped-view/export
route. Display labels are **Origin area**, **Earliest departure** and **Outing purpose**. If all groups are hidden,
the screen explains the threshold and suggests a broader grouping without exposing hidden rows or sizes.
New report counts appear on a fresh request; five checks are not necessarily five residents. AI receives only
the selected source's suppressed aggregate evidence, labelled separately from the reference baseline.

Resident explanation requests carry the same signed confirmed input as calculation. Planner explanation requests
use either the computed comparison or the stored baseline plus optional grouped results with small groups suppressed. All require session
roles and CSRF. AI runs on explicit POST only; code-calculated results remain visible with fixed text on failure.
Raw provider errors and rejected answers are not rendered. Fixed answers identify the unverified requested
answer and preserve the existing calculation. Uncertainty remains visible; cited fields are expandable under **Evidence used**.
no claim is made that these checks prove the whole explanation correct. Questions do not persist chat history.

### Custom changes and bounded options (D-54)

`web/planner_actions.py` accepts only a trip in the selected published feed and one allowed operation: remove
that trip; shift every stop time by a whole **−60 to +60 minutes** while keeping times within the same day;
or add a same-time copy on weekdays, Saturdays or Sundays. The copy retains the published route, stops and
fares and respects the engine's existing-service and validity rules: it does not create service on a no-service
holiday or outside the feed. A scenario identity is derived from the feed and accepted change; arbitrary
scenario titles, expected answers or uploaded change definitions are not accepted by the form.

Find options evaluates the **two prepared scenarios** plus feasible earlier/later shifts of **one selected
trip** in five-minute steps. The form offers a maximum shift of 0–30 minutes in five-minute increments;
there are at most **14 candidate comparisons**, over **1–16 stored reference outings**. A zero range still
compares the two prepared scenarios. Impossible same-day shifts are recorded as skipped, not silently scored.
Code orders candidates by most improved, then fewest worsened, then scenario ID for deterministic ties.
Every row retains improved, worsened, unchanged and unresolved counts. Unresolved is not a benefit or an
unchanged result; a first-ranked candidate with no improvement is not described as an improvement.
This bounded ranking does not establish a global timetable optimum, passenger benefit, demand, fleet/driver
capacity or operational feasibility.

All comparisons use deep-copied fixed baseline inputs/before-results and in-memory timetable copies. They
do not write the baseline, feed, private history or new permanent service plans. Evidence includes feed/baseline
identity, input and scenario hashes, definitions and full comparisons; option bundles retain every candidate,
rank, search bounds and skipped candidates. Planner roles, CSRF, the current baseline ID and server-side
validation apply to compare, explain and export actions; stale-baseline POSTs require reloading.

**Explain ranked options** sends only the highest-ranked candidate's computed comparison to the existing
explanation layer, not the complete ranking. It can explain that option's impacts and uncertainty, not prove
why it beats every alternative. AI runs only after an explicit explanation POST, never chooses a timetable
operation, never executes action tools, and never saves or applies a service change. Calculation and fixed
explanations remain available without live AI. Form selections and optional question/language are preserved.

## Proxy-user sessions and independent reproduction

These are procedures for collecting human evidence, not completed test results. Keep dated outcomes and the
remaining-work status in [plan.md](../plan.md#current-status). Use three people who did not build the app, identified
only as T1, T2 and T3. Run each session separately. Allow about 10–15 minutes, extending it if needed; this is
a scheduling suggestion, not a pass threshold or a new M6 target. A builder's rehearsal is separate evidence.

### Participant task card

Give participants this subsection without the facilitator answers. Start the audited demo and provide the
fictional resident and planner credentials privately. Ask them to think aloud; do not demonstrate the answers
first. Explain that all people and outings in the exercise are fictional.

| Task | Neutral instruction |
|---|---|
| A — Resident outing | Sign in as `resident-a`. Check a clinic visit on **2026-12-03**, from **松井田四つ角** (Matsuida Yotsukado) to **碓氷病院前** (Usui Byoin Mae). You can leave from **08:30**, have a **10:00** appointment lasting **60 minutes**, and need to be home by **13:00**. Enter **0 minutes** walking at each end, **0 transfers**, and leave the budget blank. Review the entered conditions, then calculate. Explain whether the visit fits, the outward and return times, the cost, and one assumption or limit in your own words. |
| B — Explanation and saved record | On the calculated result page, ask “Can I attend my appointment and be home in time, and what would it cost?” Describe whether the displayed explanation helps and whether it adds anything you cannot verify from the result. Do this **before saving**: the saved-record page has no question box. Save the outing, find it in your saved list, and reopen it. |
| C — Role boundary | While still signed in as the resident, open `http://localhost:8000/planner` directly in another tab and describe what happens. Return to the app and sign out. |
| D — Planner comparison | Sign in as `planner`. Review **Analytics → Reference outings**, then open **Timetable changes → Try a prepared change**. Separately compare **Remove the 11:35 KS trip** and **Add the 18:05 KS trip on Saturdays**. Explain which outings are helped or harmed and which results cannot be resolved. Explain what is being held constant. Request a comparison explanation under **Ask about this change** if available. Download the baseline evidence and each scenario's evidence, and open the files to check what they contain. |
| E — Sample groups | Open **Analytics → Area patterns** (`/planner#area-patterns`) and choose the **Sample checks** source. First group by **Origin area**, then by **Origin area + Earliest departure + Outing purpose**. Explain what the numbers represent, what changes between these views, and whether saving your resident outing changed these counts. For an area explanation, select the sample source with the origin-area groups in **Ask about these results**, and ask which area has the most unsuccessful checks. Download and open the grouped evidence for both views. `/planner/groups` remains a direct alternative. |

Use the app's navigation or open the planner GET pages directly if browser Back/Reload shows `ERR_CACHE_MISS`
after a form submission; record any assistance needed. Live AI is optional: record the heading and whether the
explanation is useful. A fixed explanation can demonstrate fallback behavior, but cannot prove live AI works.

### Facilitator checks and recording

Do not read this answer key aloud before participants respond. Observe what they actually do, and record
help only after they request it or become stuck. The following are expected results for the **audited feed and
16-case development baseline**, not observations of a tester:

| Check | Expected evidence |
|---|---|
| Clinic case `tc-006` | Works by the published timetable: outward **09:03–09:15**, activity **10:00–11:00**, return **11:46–11:57**, before 13:00. Adult cash fare **¥300 each way / ¥600 total**; the published one-day pass is **¥500**. Zero walking is supplied, not a verified walking route; actual travel is not guaranteed. |
| Save and permissions | The participant reopens their saved outing. Direct resident access to `/planner` is denied. This shot verifies one UI boundary, not all API/ownership tests. AI action-tool permission testing is not applicable to this implementation. |
| Baseline and scenarios | Baseline: **16 = 8 works by timetable + 7 no suitable journey + 1 unable to determine**. The cut gives **0 improved / 2 worsened / 13 unchanged / 1 unresolved**, worsening `hc-001` and `tc-001`. The Saturday addition gives **1 / 0 / 14 / 1**, improving `hc-002`. `hc-005` is unresolved. Original outing inputs and the published baseline remain fixed; scenarios change a timetable copy. |
| Groups | Area: **120 shown checks / 0 hidden groups**. All three dimensions: **0 shown checks / 66 hidden groups**, because every group is below five. These are fictional checks, not people or population demand. Private saved outings do not update these generated groups or the reference baseline. |
| Downloads | Five actual JSON downloads: baseline, two scenarios, area groups and combined groups. Open each and check its relevant counts and provenance/version fields. The combined-group export must not disclose suppressed rows. A button click alone is not proof of a downloaded file. |

For each participant, record the date, anonymous ID, tested commit and feed hash, baseline ID, approximate
elapsed minutes, and each task A–E as **completed without help / completed with help / not completed**.
Record the exact help, confusing wording, wrong interpretation, failed action and blocker; record live versus
fixed explanation separately. Summarize task completion without combining assisted and unassisted results.
Ask “What was unclear?” and “What would you change?” after the tasks. Keep real names, credentials and API keys
out of the public record. Fix a blocking issue and record any repeat as a separate attempt. Do not mark the
three-person condition passed from this checklist alone or silently count an assisted task as unassisted.

### Separate optional follow-up for D-53/D-54

Use these tasks to collect **new** evidence after the revised screens are loaded. Do not add them retroactively
to the original A–E sessions or the 20-prompt AI evaluation. Give the participant only the neutral task table;
keep the facilitator checks below separate. The same prepared computer may be used in individual sessions:
sign out, close the previous participant's result tabs and begin afresh without showing their answers.

| Follow-up task | Neutral instruction |
|---|---|
| F — Define a change | In **Timetable changes → Try your own timetable change**, choose a published trip and test a five-minute shift. Describe the effect, who or what the counts represent, and what remains fixed. Open the before/after details, then download and inspect the evidence. Record the exact trip and shift selected. |
| G — Compare options | In **Find options**, choose the same trip and a 15-minute range. Compare the options and explain how you would interpret the first-ranked choice, the harms and unresolved results. Request an explanation, describe what it supports and cannot establish, and open the options evidence download. |
| H — Interpret city context | Find the population and commuting cards in Analytics. Describe the year, units and geographic coverage, use a source link, and explain how these numbers relate to the reference and grouped outing checks. |
| I — Read the map | Use the combined Routes and stops map. Find a stop name, pan and zoom, check that GTFS routes and stops move with the streets, and try Reset map view. Describe what the view does and does not show. Report tile-loading failures and any use of the SVG fallback separately. |

**Facilitator checks, not advance answers:** record every actual count instead of prescribing a winning
custom change. Check fixed inputs/baseline, all four count categories and retained form settings. Ranking is
bounded code evaluation; the explanation sees only the top candidate, with no AI action tools. Confirm that
the participant distinguishes 2020 citywide people counts from generated checks and bus demand. Street tiles
need network access; record tile failures, retained GTFS vectors and no-JavaScript SVG behavior separately. Keep real downloaded files
as separate evidence and verify the relevant versions/counts. Record comprehension, assistance and limitations
as well as task completion. For each F–I attempt, record the tested commit **and any local uncommitted changes**,
feed/baseline identities, anonymous participant ID, date, elapsed time, actual outcomes and live/fixed AI
heading. No prior tester or AI score certifies these added features; results and any remaining work go only
in [plan.md Current status](../plan.md#current-status).

### Independent README reproduction (M7)

Ask a student outside the build team to follow [README.md](../../README.md) in a fresh checkout on their own
computer. They may also be a proxy tester, but record this as a separate exercise. Before starting, agree the
commit being tested and make the retained **public transport** files `data/raw/annaka/feed.zip` and
`data/raw/annaka/manifest.json` available with their source/licence attribution. A clone alone does not include
this ignored snapshot. Do not give them an already configured application database, account file, `.env`, or
another person's API key.

1. Clone the repository, record `git rev-parse HEAD`, and follow the README's fresh environment/install steps.
2. Put the retained ZIP and manifest at the paths above. Verify the ZIP's SHA-256 against the audited value
   in README: `9977c46c8d03c473f584535df103977f6c2ee25daa6abfe84307a45eb6b171a5`.
   Follow the README's run steps, using `scripts/fetch_gtfs.py --from-disk` in place of the default download
   command, as the README describes. Missing files or a different hash are a blocker for this same-snapshot exercise; do not
   quietly download the latest feed or change expected results.
3. Run `scripts/setup_demo.py` once in this fresh checkout to generate its own fictional accounts, then
   `scripts/prepare_demo.py` and the README server command. Read the new credentials privately. Do not copy
   `data/app.sqlite` or `secrets/demo-accounts.txt` from a builder's computer. The timetable database is rebuilt
   from the audited ZIP, rather than copied.
4. Reproduce the resident calculation, the **16-case 8/7/1 baseline**, both scenario comparisons and grouped
   results above, and open the downloaded evidence. Run the documented tests, recording skips as well as
   passes/failures. Use the Windows temporary-folder workaround in the developer notes of [plan.md](../plan.md#current-status) if that
   documented problem occurs.
   Deterministic calculations and fixed explanations must work without AI. Optional live AI uses only that
   student's own locally configured key; its availability is recorded separately.
5. Record anonymous tester ID, date, operating system/Python version, commit hash, full feed hash, baseline
   ID and counts, outcome of each check, elapsed setup/run time, help given, and exact blockers. A run that
   needs undocumented developer intervention is not a clean independent reproduction: amend the README and
   record a fresh attempt. Record a pass only after the student actually reproduces the agreed results.

## Decision log

### 2026-12-02 12:16:28.133 (Boston) — Purpose and explicit shared-check workflow (D-58)

- **Request:** Alex asked for a purpose dropdown and a reporting/aggregation flow from resident submissions to
  the planner. This extends the class flow; it is not an instruction to expose existing private histories.
- **Design:** optional fixed-list purpose; preview and explicit share on a calculated result; resident/CSRF/
  signature checks; server-computed status; coarse storage with feed identity and duplicate protection. Planner
  source selection keeps submissions apart from the 120 generated checks, with k=5 applied to HTML, JSON and AI.
- **Boundaries:** the 16-case baseline and all timetable comparisons remain unchanged. The separate ODPT
  no-store public proposal remains open. D-58 records Alex's explicit instruction and Taka's unrecorded confirmation.
- **Body changes:** input/confirmation contracts, report flow, source-aware aggregation and sample-test instructions.
  Design details are in the [R9 unit](r9-grouped-checks.md#decision-log); validation belongs only in plan.md.

### 2026-12-02 11:19:42.731 (Boston) — Apply second-round presentation feedback (D-57)

- **Evidence and request:** Alex supplied `3 testers round 2.docx`, said the three testers had tried it again,
  and explicitly requested the changes. The report contains annotated screenshots and suggestions; it supplies
  no new per-task outcomes, timings or completion records. It is feedback, not a new acceptance result.
- **Interpretation:** Image 1 circles the three inline planner shortcuts, not the main navigation. Image 5 shows
  the two scenario-purpose cards, not the executable scenarios. Image 9 places city context before the AI section;
  the instruction moves that context to the bottom. Apply consistent green buttons and supported name readings
  throughout both workspaces, retaining original names and underlying data.
- **Clarification:** Image 2 has no visible circle. At 11:23:36.994 Boston, Alex chose “Also shorten the explanatory text”.
  Keep sample/check-count labels, actual counts and suppression meaning; put longer explanations in details.
- **Record:** D-57 captures Alex's explicit authorization; Taka's confirmation is unrecorded, with no additional
  gate for the requested implementation. Update the README and city-context recording direction. Earlier tester
  evidence and decisions remain unchanged; verification outcomes belong only in plan.md.

### 2026-12-02 08:12:36.265 (Boston) — Overlay routes and stops on the street map (D-56)

- **Request:** Alex clarified that the street map should be overlaid with the routes-and-stops diagram, combining
  the two displays. This is an explicit refinement of D-54; Taka's confirmation is not recorded.
- **Design:** Use locally vendored Leaflet 1.9.4 JavaScript/CSS and BSD 2-Clause licence, with one EPSG:3857 map
  showing OSM tiles beneath GTFS route lines and neutral stops. Pan/zoom the layers together; preserve public
  geometry, visible attribution and source distinctions. The former separate iframe is replaced.
- **Fallback and scope:** Failed tiles leave vectors visible; no-JavaScript fallback is a local coordinate-based
  SVG. Tile access follows OSM policy, with no offline prefetch. No private data, selected journeys, outcome
  markers, routing or permission changes are introduced. Prior D-53/D-54/D-55 records remain unchanged.
- **Recording:** Update the map task and video shot to the single combined view. Observe actual street-tile and
  fallback behavior separately; validation outcomes remain in plan.md, not inferred from earlier sessions.

### 2026-12-02 07:43:25.086 (Boston) — Use product wording without obscuring sample provenance (D-55)

- **Request:** Alex asked to remove repeated class/demo/fictional wording from the visible interface, acknowledged
  the classroom demonstration and planned another round with three testers.
- **Direction:** The explicit request authorizes the wording change. Taka's confirmation is not recorded; D-55
  remains open in the build brief without creating a new gate for the authorized implementation.
- **Design:** Use Reference outings and sample checks, with a small Sample data label beside generated statistics.
  Remove the global demo footer. Keep source and export provenance; AI uses neutral wording and answers honestly
  about generated origins. Data, engine, baseline and access behavior are unchanged.
- **Evidence:** Preserve all previous tester records and decisions. A planned repeat session is not a completed
  validation; current status and subsequent results belong in plan.md.

### 2026-12-02 04:15:04.318 (Boston) — Explicitly include the expanded planner controls (D-54)

- **Question:** whether the requested follow-through should include custom timetable changes, evaluated suggestions, official city context and an actual street map now.
- **Considered:** leaving these larger requests as later ideas versus a bounded implementation that preserves the audited baseline and separates factual city context from demonstration outings.
- **User direction:** Alex explicitly chose the expanded work at this timestamp, following the 04:06:16.673 request. Taka's confirmation is not recorded; this entry does not assert joint acceptance. See the D-54 register row.
- **Design:** one allowed trip change, bounded code-ranked comparisons, AI explanation of the top comparison only, dated official context, and a separate OpenStreetMap iframe with offline GTFS context retained. No AI action tools, permanent timetable writes or changes to private records.
- **Body changes:** document limits, sources, role/CSRF and stale-baseline checks, evidence fields and separate follow-up tasks F–I. The original three tester reports and 20-prompt AI evaluation are not evidence that these additions were tested.

### 2026-12-02 04:06:16.673 (Boston) — Act on the three testers' usability feedback (D-53)

- **Question:** how to address confusing planner navigation, dense explanations and metadata, hard-to-read map markers and scenario effects, and single-line evidence files.
- **Considered:** retaining the existing presentation versus consolidating related views and showing the decision-relevant results first while leaving provenance and uncertainty available.
- **User direction:** Alex requested the work at this timestamp. Taka's confirmation is not recorded; joint acceptance is not inferred. See the D-53 register row and the later explicit D-54 expansion.
- **Design:** Analytics contains Reference outings and Area patterns; Timetable changes shows benefit/harm counts and before/after reasons; maps use neutral route/stop context; explanation evidence and version details are expandable; downloads use indented JSON. Fictional-data and uncertainty qualifications remain.
- **Body changes:** update the design and A–E navigation while preserving the same fixture inputs and expected counts. Keep historical session outcomes untouched and record any new rehearsal separately.

### 2026-12-02 03:33:26.294 (Boston) — Record the tester report and reproduction confirmation

- **Evidence received:** Alex supplied `3 testers.docx` and reported Taka's statement that the outside-team participant had rerun the whole demo after installation. The original document is preserved; its SHA-256 at review was `b897407e8a68a97c7a4c0feab9e922c77a68b4cd5309aadfd7ba3cf42b4b2fa5`. Read its text, three setup tables and twelve screenshots, and inspected the four scenario/group exports referenced in the IDE.
- **Clarification:** At 03:36:52.851 Boston, Alex answered “Yes—same snapshot and all results matched” to the retained-November-19-feed, baseline and two-scenario reproduction question. Keep this as Alex's confirmation through Taka of the outside-team run; do not present local downloads as that person's artifacts or infer their exact commit, OS, timing or assistance.
- **Handling:** Preserve the reported completion labels alongside comprehension complaints, session durations and mostly fixed explanations. Document instructions such as “remove” or “delete” are tester suggestions, not authorization to edit the product. Distinguish expected group suppression and fallback from demonstrated calculation errors. Outcomes and follow-up findings are recorded only in [plan.md Current status](../plan.md#current-status).
- **Scope:** No code, acceptance threshold, R8/R9 contract or ODPT decision changed. The old pending-M7 confirmation item was removed from the active plan agenda; dated historical reports remain intact.

### 2026-12-01 19:24:08.745 (Boston) — Restore the local demo and bound idle browser connections (D-50)

- **Trigger:** Alex supplied a screenshot of localhost refusing the connection. No listener was found on port 8000; restarting the existing server initially served the login page, then later requests stalled while Chrome connections remained open.
- **Cause and repair:** The standard serial WSGI handler can wait indefinitely for a request on an accepted socket. Added a two-second socket I/O timeout with quiet closure, retaining serial application execution and existing authorization. The isolated regression covers idle and incomplete requests, including a complete application response that takes longer than its socket timeout.
- **Scope:** Runtime bug fix within the existing local-workspace integration, with README restart instructions; no new feature or scope decision. Reused the databases and configured AI client without rerunning setup, fetching data or making live AI requests. Validation is recorded only in [plan.md Current status](../plan.md#current-status).

### 2026-11-29 13:46:21.338 (Boston) — Alex chooses the dated next-day button (D-52)

- **Question:** when a resident asks about the next day, how should the app check the same outing on that date?
- **Considered:** automatic rerun from the AI question versus a button showing the exact next date.
- **Decided:** Alex explicitly chose the dated button. D-52 records that choice; Taka's approval is not recorded.
  The click confirms the selected outing date plus one day with all other inputs preserved. AI does not execute
  the action, and the existing authorization and confirmation checks protect the calculation.
- **Body changes:** document the button, its separate save step, feed-validity behavior and maximum-date note
  in this unit, with public usage instructions in README.
- **Verification recorded:** 8 new cases in `tests/test_next_day.py` cover input preservation, optional values,
  month/year/leap-day changes, outside-feed results, confirmation/CSRF/role checks, unchanged saved evidence,
  no AI calls and the maximum date. Those cases plus the existing web workflow, security and integration tests
  passed together: **35 passed in 55.07s**, using a unique temporary directory. This is implementation evidence,
  not a human evaluation grade or Taka's approval.

### 2026-11-27 23:21 — Taka's notes after trying the planner screens

- **Question:** Taka ran the demo and recorded what the planner screens lack. Most points are not for the class final.
- **Notes:**
  - *Baseline:* the map is hard to read; the works/fails marker at each start stop may be unnecessary.
  - *Scenarios:* the AI explanation works but is slow. The comparison does not say how many of how many outings improved, nor what the change would cost. The
    reason for each change is not given. A planner may need to create changes, not only pick prepared ones.
  - *Groups:* the purpose of the analysis is unclear, and "area" does not say whether it is the origin or the
    destination. It may need a map, an AI summary of the patterns with possible timetable changes, and
    population or flow statistics.
- **Decided:** nothing yet; recorded as open. Which points, if any, enter the Dec 3 cut line or the ODPT version
  is for Taka and Alex (no register row until decided).
- **Body changes:** none.

### 2026-11-27 17:57:37 — Prepare human-test and reproduction instructions

- **Question:** how can the planned proxy sessions and outside-team README reproduction collect usable evidence?
- **Considered:** neutral tasks versus coached answers; live AI versus fixed fallback; a fresh data download
  versus the retained audited snapshot; genuine human observations versus a builder's rehearsal.
- **Process:** add separate participant and facilitator instructions, anonymous per-task outcomes, and fresh
  setup with the audited ZIP/manifest. This is documentation of existing checks, not a new scope decision.
- **Body changes:** bilingual protocol above; current completion records belong only in README. No tester
  result, invitation, or independent reproduction is asserted by preparing these instructions.

### 2026-11-27 17:47:43.963 — Alex approves D-50 after the guided rehearsal

- **Question:** does Alex accept the implemented screen/export integration after reviewing its behavior?
- **Decision:** Alex explicitly wrote “I approve D-50 and revised fallback”. Together with Taka's Nov 27 approval,
  this accepts D-50: fixed-input comparison with the saved baseline, stale-request rejection, versioned evidence
  downloads, explicit AI requests with safe fallback, and separate fictional groups with k=5.
- **Scope:** acceptance of this integration; proxy-user testing, independent reproduction and final submission
  remain separate checks. Revised-fallback acceptance is recorded in the R8 unit under D-45/D-46/D-49.
- **Body changes:** remove proposal wording; update the bilingual decision register from Alex-pending to joint
  acceptance. Earlier history and the historical evaluation grades are retained.

### 2026-11-26 13:39:01.651 — Connect agreed engines to screens (D-42–D-50)

- **Question:** how should Alex’s screens expose Taka’s implemented contracts?
- **Considered:** existing input validation, signed confirmation, immutable baseline, scenario engine, explanation checks and grouped suppression.
- **Implementation for review:** preserve those contracts through web forms and evidence downloads; D-50 records the concrete integration proposal without inventing joint approval.
- **Body changes:** expanded inputs and result details, explicit explanation requests, scenario/group routes and JSON evidence contract. Current verification results belong in README only.


### 2026-11-20 17:13 — Status moved out of the body (D-35)

- **Question:** under the new rule, current status is written only in README.md. What happens to the status in
  this body?
- **Decided:** moved to README.md ("Status by unit"); the body keeps the design. The removed text, kept here
  word for word:

  > This contract freezes the midpoint slice; appointment windows, checked walking connections, transfers and
  > fares/budget remain in the full Dec 3 target.
  >
  > This completes the shared form → calculation → planner demonstration using the same engine;
  > live grouped resident submissions (R9) and timetable scenarios (R6) are separate final-delivery work.
  >
  > There is no AI tool surface yet to test.
  >
  > Real-feed reference checks cover five documented
  > outings: two previously human-checked and three newly source-checked, awaiting Alex/Taka confirmation.
  > None of these five is claimed as held out.
  >
  > Verified locally on November 19: `.venv/Scripts/python.exe -m pytest -q` completed with **145 passed**
  > (including the real downloaded feed, no skipped cases). A separate live HTTP rehearsal passed resident login,
  > review, calculation with 5+5 minutes walking (home 12:33), private save, resident/planner role denial, logout,
  > planner SVG/map response, the five-row baseline API and the unknown-outcome filter. The owned test server
  > was stopped. Baseline ID: `7f9c3e50ee142fcad76b50fdbb1db40d9a0f9e003a23bfc6d32ba71333d89a5d`.
  >
  > Visual browser rehearsal remains unverified: Computer Use stopped because it could not confidently identify
  > the active browser URL on Windows. This is separate from the successful HTTP and automated checks; rehearse
  > the screen layout before recording. Three new reference cases still require human confirmation.
  >
  > On November 19 at 06:55 Boston, Alex reported **66 passed, 2 warnings, 79 errors** from the normal terminal.
  > A diagnostic sandbox run subsequently completed with **145 passed in 66.62s**. The default pytest temporary
  > root was owned by `CodexSandboxOffline`, with access granted only to its owner, SYSTEM and Administrators;
  > Alex's 06:58 traceback confirms `PermissionError: [WinError 5]` while listing that folder. Exactly 79 test
  > cases depend on temporary fixtures, matching the error count. `.pytest_cache` has the same ownership and
  > permissions; it may explain the two warnings, whose text was not supplied. The README gives a unique
  > `--basetemp` command with the result-cache plugin disabled, avoiding both locations without changing app
  > code or access rights. Alex's screenshot shared at 07:22 Boston confirms the isolated normal-terminal run:
  > **145 passed in 58.24s**, with no warnings or errors listed in its final summary. The workaround succeeded;
  > the existing folder permissions were not changed. The original warning messages remain unverified.
- **Body changes:** status sentences removed or replaced by pointers to README.md and the files' own records.

### 2026-11-19 07:22:55.321 — Confirm the successful normal-terminal rerun

- **Question:** does the supplied screenshot establish that the test command now succeeds in Alex's terminal?
- **Considered:** the visible unique temporary-folder command, disabled result cache and final summary of 145 passed in 58.24s.
- **Decided:** mark the isolated rerun successful and use its real summary for the video. The workaround avoids the restricted folders; it does not repair their access rights.
- **Body changes:** replaced the pending rerun status with the screenshot-supported result and linked the recording guidance through its own decision log.

### 2026-11-19 06:58:55.076 — Confirm the temporary-folder permission failure

- **Question:** the supplied traceback reports access denied when pytest lists `pytest-of-limyu`.
- **Considered:** confirmed restrictive sandbox ownership, exactly 79 cases requiring temporary fixtures, and the same ownership on the result-cache directory.
- **Decided:** use a fresh GUID-named temporary directory and disable only the result-cache plugin for the user's rerun; no tests are excluded. The warning causes and user's rerun outcome are not yet verified.
- **Body changes:** replaced the tentative cause with the confirmed traceback evidence and added cache isolation to the README command.

### 2026-11-19 06:55:31.894 — Investigate the normal-terminal test errors

- **Question:** why did the recording run produce 66 passes, two warnings and 79 errors?
- **Considered:** shared fixture setup errors, a fresh diagnostic run, and the Windows permissions on pytest's default temporary root. The sandbox run passed all 145 tests; it does not establish success in Alex's terminal.
- **Decided:** request the first traceback and provide a unique temporary directory for the normal-terminal rerun. Preserve app code, accounts and folder permissions; do not infer 79 independent application bugs from the summary.
- **Body changes:** recorded the evidence and outstanding confirmation, added bilingual README troubleshooting and linked it from the recording guide.

### 2026-11-19 03:57:50.209 — Restore the original midpoint workflow (authorized by Alex)

- **Question:** can the original proposal's working engine, both workspaces, role checks and baseline map
  be demonstrated before recording the midpoint video?
- **Considered:** the existing direct-bus engine and two checked outings; public minimal pages lacked access
  checks, confirmation, provenance and stored map results. The full December scope remains separate.
- **Decided:** build the complete local midpoint path, freeze its input contract and source snapshot, add
  five-case evidence with honest review status, and keep changes local on `main`. Do not commit or push.
- **Body changes:** recorded the contract, ownership model, explicit baseline preparation, map meaning and
  verification boundaries above. The user still needs to confirm the three additional reference checks.

---

# 単位：中間の住民・担当者画面、権限、基準

現行の契約：中間の流れにD-42/D-43の入力、D-50の画面接続、D-52の翌日確認、D-53/D-54の担当者画面と限定範囲の仮想変更、D-55の画面の表現、D-56の統合地図、D-57の2回目の配置・名前の改善、D-58の目的と明示的なローカル報告を加えます。R2〜R9、ローカルR16と両画面の権限に対応します。承認記録はbuild briefの決定台帳、検証状況はplan.mdに置きます。出典と外出の照合は
[midpoint-reference-checks.md](midpoint-reference-checks.md) を参照してください。

## 入出力

中間の入力は `engine/inputs.py` の版 `1`：`outing_id`、運行日 `date`、`origin`、1件の
`destinations`（`stop`、`activity_min`）、`earliest_departure`、`return_deadline`、
`walk_home_min`、`walk_dest_min`、`max_transfers` です。日付は `YYYY-MM-DD`、時刻は同じ日本の
暦日の `HH:MM`。用事は整数1〜1440分、各端の徒歩は整数0〜240分で、画面の選択肢は0/5/10/15分です。
省略した徒歩は明示的に0分としますが、時刻表の欠損は0にはしません。乗り換えは片道0または1回（D-42）、予約時刻と予算は任意（D-43）です。
未知の停留所や有効期間外はエンジンが「判定できない」を返します。不正な日付や負の分数は入力エラーです。

D-58では任意のトップレベル `purpose` を追加し、`hospital`、`shopping`、`office`、`leisure`、`other`、`unspecified`を受け付けます。
画面では `unspecified` を Prefer not to say と表示します。目的のない従来入力も有効で、入力した目的は検証し、確認・翌日計算・個人保存で保持します。
目的は経路計算を変えません。

徒歩は往復に使う仮定であり、計算した距離や確認済み経路ではありません。予約時刻・乗り換え・運賃と予算は既存のエンジンに渡します。予約と予算の空欄は省略し、0円の予算は保持します。
未対応や不明な条件項目は無視せず拒否し、明示した照合用メタデータだけを保持します。期待結果を計算には使いません。
エンジンの3種類の結果・理由・行き／用事／帰り・前提に、画面と基準の結果では `data` として
出典・利用条件・取得日時・有効期間・フィードID／版・SHA-256 を付けます。エンジンは保存領域を読みません。

## 画面の流れ

架空の住民がログインし、条件を入力・確認して計算します。確認時の条件をセッションごとの署名に結びつけ、
変更したら再確認します。保存時もサーバーで再計算し、本人だけが自分の外出一覧と結果を読めます。
目的は任意に選べ、**Share with planner** では保存とは別に粗い報告を確認して共有します。個人用保存だけでは報告を作りません。
担当者はAnalytics（`/planner`）でReference outingsとArea patternsを同じページで閲覧します。
参照外出の基準・件数・地理的背景を示し、個別の外出・絞り込み・旅程詳細は開いて確認します。
Area patternsは選択フィードの共有判定を既定とし、別の生成サンプルも選べます。Timetable changes（`/planner/scenarios`）では準備済みまたは
担当者が定義する1変更を比較し、Find options（`/planner/options`）では限定範囲の候補をコードで計算して並べます。
いずれも個人の保存記録、保存済み基準、公表時刻表を変更しません。

住民の結果には **Check next day — YYYY-MM-DD**（D-52）を表示します。対象は選んだ外出日の1日後で、
現在の日付の翌日ではありません。押す前に正確な日付を示し、押す操作でその日付を確認して既存の住民用処理で計算します。
他の入力はすべて保持し、任意項目の省略、0円の予算、選択肢以外でも受理された徒歩分数も引き継ぎます。
対象の外出をセッションとフィードに結びつける署名を新しく作り、通常のサインイン・住民権限・CSRF・確認署名の検証を適用します。
この操作はAIを呼ばず、自動保存や保存済み外出の変更、担当者の基準の変更をしません。新しい結果を残すには別に明示して保存します。
対象日がフィードの有効期間外なら「便がない」ではなく `unable_to_determine` を返します。
`9999-12-31` ではボタンを省き、翌日の確認ができない旨を示します。現在の結果はそのまま表示します。

`scripts/prepare_demo.py` は同じエンジンで外出ファイルを一括計算し、入力契約・出典・入力・結果の
ハッシュで版を識別して保存します。担当者ページを開いても保存済み参照基準を再計算・変更しません。
集計は選んだ軸で計算でき、明示した比較操作では別の変更後結果を計算します。同じ内容の基準準備は同じ版を返し、
変更時は以前の版を残します。住民の保存は基準を変更しません。住民の集計R9 と時刻表変更R6 は
別の単位です。

### 明示的な住民報告（D-58）

結果の報告プレビューは出発地域・選択した目的・出発時間帯・計算結果・時刻表を示し、担当者には5件以上の集計だけを見せると説明します。
アカウント識別、正確な停留所、外出日、旅程全体は渡しません。送信は住民セッション・権限・CSRF・変更されていない確認署名を必要とし、
結果はサーバーで再計算して申告値を使いません。市へ送信せず、不明の結果も不明のままです。

報告用の別表はデータ層だけが書き、粗い項目・フィード識別・内部の所有者と重複防止ダイジェストを保持します。生の外出入力はその表に残しません。
同じアカウント・入力・フィードは一度だけ数えます。地域は明示的な既存の出発停留所一覧に基づき、対応がなければ未割当です。
従来ストアに表がなければ閲覧は空の集計を返し、保存領域を作りません。共有は個人保存・参照基準・サンプル・比較計算を変えません。
ODPT公開版の保存しないプレビュー案とは別です。詳しい契約は [R9の単位](r9-grouped-checks.md)に置きます。

## 画面の表現とデータの由来（D-55）

画面では授業・デモ・架空という表示を繰り返さず、通常の操作の言葉を使います。固定した比較用の集合は **Reference outings**、
生成した記録は **sample checks** と呼びます。生成した統計のそばに小さく **Sample data** と表示し、共通のデモのフッターは
置きません。ナビゲーション・フォーム・結果文・AI の説明で同じ中立的な表現を使います。由来を聞かれた場合、AI はサンプルの
記録が生成されたものと答え、観測した住民の需要としては扱いません。

変更は表示に限ります。生成したデータ、実際の時刻表、年を明示した市の公式統計は区別したままです。根拠のダウンロードと出典の
詳細には、由来・ハッシュ・範囲を残します。計算、基準の不変性、認証、権限、保存した外出を本人だけが読める扱いは変えません。
準備スクリプトの名前と過去の根拠は元の表現を保ちます。製品らしい画面は、本番サービスとしての公開や検証を意味しません。

**2回目の改善（D-57）。** 担当者の導入部で重複するショートカット行と、準備済みシナリオの目的を示す2枚のカードを外します。
主なナビゲーション、参照と集計の節、シナリオの選択肢と実行操作は残します。根拠のダウンロード、サインアウト、地図の拡大・縮小を
含む操作ボタンは緑色で統一します。市の公式背景は説明、出力、版・出典の詳細より後の本文の最後に置きます。Area patterns には短い
サンプル・人数でなく判定件数という表示、表示・非表示の件数、k=5 の意味を残し、割合と非表示の長い説明は開ける詳細に置きます。

`--romaji` では、対応する名前の元の日本語と同じローマ字読みを、住民の保存一覧、担当者の選択肢、変更比較・候補、集計の名前、
AI・定型の説明で一貫して併記します。繰り返し整形しても読みを重複させません。読みは出典にあるカナまたは対応する名前の対応表から
得て英語の意味を創作せず、対応する読みがなければ元の表記を残します。アプリで指定した6つの地域名だけは、特定の GTFS 停留所の
カナ全体が対応表と一致する場合に限り、その先頭部分の読みを使います。表示用の読みであり、地区の公式英語名ではありません。
OSM の画像タイル内の文字は提供元の表示のままにします。入力識別子、保存記録、計算の根拠、JSON 出力を書き換えず、
権限も変えません。

| アプリの地域名 | 必要な GTFS 停留所と一致させるカナ | 作る読み |
|---|---|---|
| 秋間 | 秋間公民館前 = あきまこうみんかんまえ | あきま |
| みのりが丘 | みのりが丘３番街 = みのりがおか３ばんがい | みのりがおか |
| 遠丸・城下 | 遠丸団地 = とおまるだんち **かつ** 城下橋 = じょうかばし | とおまる・じょうか |
| 原市 | 原市小前 = はらいちしょうまえ | はらいち |
| 磯部 | 磯部駅 = いそべえき | いそべ |
| 松井田 | 松井田四つ角 = まついだよつかど | まついだ |

出典の読みが欠ける、または一致しなければ、新しい対応は作りません。既存の読みのキーは維持します。

## 権限とローカル実行

`setup_demo.py` は住民2名と担当者1名の架空アカウントを作り、ランダムなパスワードをGit対象外の
`secrets/demo-accounts.txt` にだけ書きます。パスワードはソルト付きPBKDF2-SHA256、セッションは
8時間有効でトークンのハッシュだけを保存します。5分間に5回の失敗でそのユーザーのログインを制限します。
Cookie はHttpOnly・SameSite=Strict（HTTPSならSecure）。状態を変えるフォーム／API はCSRFを確認し、
ログアウトでセッションを無効化します。権限はサーバー側のセッションから決め、保存データは所有者で絞ります。
権限違いは403、他の住民の保存データは404、未認証API は401です。説明の経路も役割とCSRFをサーバー側で確認してからR8へ証拠を渡します。
現在の説明クライアントには操作ツールやその実行処理がないため、UI/APIの権限テストをAIツールの権限テストとは呼びません。
架空データを使うlocalhost の授業用実演であり、外部公開サービスではありません。

`scripts/serve.py`のローカルWSGIサーバーは`127.0.0.1`だけで受け付け、要求を順に処理します。
要求ハンドラーのソケットI/Oは2秒でタイムアウトし、その接続を静かに閉じます。ブラウザーが要求を送らない接続や
ヘッダーを送り終えていない接続で、後の要求が無期限に止まるのを防ぎます。計算やAI呼び出し全体を2秒に制限するものではありません。
`tests/test_local_server.py`で通常の要求、アイドル接続、未完のヘッダー、遅いアプリ処理を独立したローカル接続で確認します。
準備済みのデモを再起動するときはサーバーのコマンドだけを実行します。

## 地図と出典

統合した地図と代替の SVG は GTFS の座標と実際の shape を使い、shape がなければ停留所を結ぶ模式線と明記します。
欠損座標は省略し、0にはしません。同名停留所は代表する標柱であり、自宅や徒歩経路ではありません。
担当者の全体図は中立の停留所の点、路線ラベルと色の凡例を使い、出発地の成立・不成立の印や結果の凡例は出しません。
ホバーまたはキーボードのフォーカスで停留所名を表示します。結果の件数と個別理由は参照外出の欄に残します。
外出行を絞り込んでも地理的背景は残ります。路線形状は複数の運行日にわたる背景で、選択した旅程でも、
すべての外出日に全路線が走るという主張でもありません。SVG の従来の結果印モードは残し、Analytics とその代替表示では
中立の路線・停留所の背景を使います。
安中市あんバス4路線（CC BY 4.0）、11/19 取得、ID `9977c46c8d03`、有効期間2026-05-15〜2027-03-31。
完全なハッシュ・PDF照合・版表記の違いは照合記録にあります。安中駅〜市役所線・碓氷線・アンナカを含まず、
対象範囲と監査済み交通データは変えません。

**路線・停留所・街路を1つの地図に重ねます（D-56）。** ローカル配信の [Leaflet 1.9.4](https://leafletjs.com/reference-1.9.4.html) が、
GTFS の路線の線と中立の停留所の印を OpenStreetMap の街路タイルに重ねます。両方が Leaflet の EPSG:3857 の表示を使い、
移動・拡大しても位置関係を保ちます。**Reset map view** で最初の範囲へ戻ります。最初の範囲は有効な公開座標から決め、欠損は省き、0や無関係な場所で埋めません。
[Leaflet の版を固定したソース](https://github.com/Leaflet/Leaflet/tree/v1.9.4)を `src/lwd/web/static/vendor/leaflet/` に BSD 2-Clause ライセンスとともに同梱し、JavaScript と CSS を
CDN ではなくローカルから配信します。

街路タイルにはネット接続が必要です。タイルの層が読めなくてもローカルの路線と停留所は残り、JavaScript が使えなければ座標に
基づく SVG を使えます。これは図であり、保存した街路画像ではありません。選択した便、成立・不成立の印、個人の外出は地図に
載せず、どちらの層も徒歩経路の検証や監査済み交通データの変更はしません。外部への要求は表示中の公開タイル座標と通常の
ブラウザヘッダーであり、個人の外出入力や結果は含めません。

[OpenStreetMap の出典](https://www.openstreetmap.org/copyright)を見える位置に保ちます。[タイル利用方針](https://operations.osmfoundation.org/policies/tiles/)に従い、
HTTPS のタイル配信先、通常のブラウザキャッシュ、有効な Referer を使います。閲覧中の地図に応じて取得し、一括ダウンロードや
オフライン用の先読みはしません。背景画像をプロジェクトのデータベースには保存しません。

## 市の公開統計の背景（D-54）

Analytics の最下部、説明・出力・版と出典の詳細の後に `data/context/annaka.json` の4項目を表示し、データ層で検証します。2020年の安中市の人口、
65歳以上の人口、市外への通勤・通学者、市外からの通勤・通学者です。各カードに年、単位、出典、限界を残し、
欠損数値はUnknown、記録された0は0と表示します。市全体の公式事実は架空判定、参照外出、個人記録と別で、
2026年人口推計、バス乗客、1日の移動回数、変更で助かる人数ではありません。この背景と道路地図は旅程計算や
限定範囲の順位付けの入力にはしません。

2020年国勢調査の数値を再掲した安中市の
[第4次男女共同参画計画・印刷5ページ](https://www.city.annaka.lg.jp/uploaded/attachment/10798.pdf#page=10)と
[都市計画マスタープラン・印刷11ページ](https://www.city.annaka.lg.jp/uploaded/attachment/17073.pdf#page=11)が出典です。
JSONには発行元、リンク、出典を残します。少量の事実の要約だけを含み、元PDFのオープンライセンスを主張せず、
[市の著作権案内](https://www.city.annaka.lg.jp/site/userguide/6997.html)へリンクします。原文、図表、PDFはカードへ複製しません。

## 検証

入力、出典、欠損座標、基準の不変性、地図、セッション失効・偽造・CSRF・役割・所有者制限と、
確認→計算→保存→担当者の通しのテストを用意します。実データの5件は[参照の単位](midpoint-reference-checks.md)の
記録つきの外出です。未見評価とは呼びません。実行手順はREADMEを参照してください。

## 統合した画面と根拠（D-44〜D-50、D-53/D-54）

担当者の比較は保存済み基準の入力と変更前結果を使い、準備済みまたは許可した独自変更をメモリー内の時刻表コピーへ
適用して変更後を計算します。POSTには基準IDを付け、基準が変われば再読込が必要です。4分類はR6の意味を保持します。
字下げしたJSON出力には基準ID、入力契約、フィード出典、固定入力、シナリオ定義とハッシュ、全比較を含めます。
画面では未解決も含む参照集合全体を分母に件数と割合を示し、悪化を目立たせます。各外出を開くと前後の理由と旅程を確認できます。

R9は住民の共有と生成サンプルを別々にk=5で集計します。報告は選択したフィードID・ハッシュに限定し、サンプルは従来の元データハッシュを保持します。
出力は出所・フィード・表示群・非表示群数だけで、抑制群・生の報告・所有者識別は含めません。個人用保存はどちらも更新せず、軸を変えても出所を保持します。
AnalyticsのArea patternsへ統合し、
`/planner/groups`は直接表示・出力用として残します。表示名はOrigin area、Earliest departure、Outing purposeです。
全群が非表示なら閾値と広い集計軸への案内を示し、非表示行や各群のサイズを明かしません。
新しい報告は再読込で反映し、5件が5人とは限りません。AIにも選択した出所の抑制済み集計だけを渡し、参照基準とは区別します。

住民の説明には計算と同じ署名済み入力、担当者の説明には計算済み比較または保存済み基準と必要に応じた抑制済み集計を
渡します。すべて役割とCSRFを確認し、AIは明示POSTだけで呼びます。失敗しても計算結果と定型文を残し、
生のプロバイダーエラーや拒否した回答は表示しません。定型文は質問への未検証と既存計算の範囲を明記し、
不明点を表示、根拠のパスはEvidence usedで開けます。検査が全文の正しさを証明するとは言わず、質問履歴は保存しません。

### 独自変更と限定範囲の候補（D-54）

`web/planner_actions.py`は選択したフィードの公開便と、許可した1操作だけを受け付けます。便の削除、全停留所時刻の
整数−60〜+60分のずらし、または同時刻のコピーを平日・土曜・日曜へ追加する操作です。ずらした時刻は同じ暦日内に
収めます。追加コピーは公開便の路線、停留所、運賃を保持し、既存の運行日・有効期間の規則に従います。
全便運休の祝日やフィード外の日に運行を作りません。IDはフィードと受理した変更から作り、任意の題名、期待回答、
アップロードした変更定義はフォームで受け付けません。

Find optionsは準備済み2シナリオと、選んだ1便の前後5分刻みの実行可能なずらしを比較します。画面の最大範囲は
0〜30分を5分刻みで選び、最大14候補、保存済み参照外出1〜16件で計算します。0分でも準備済み2件を比較します。
同日内に収まらない候補は省略理由を記録し、黙って採点しません。コードは改善最多、悪化最少、同点はシナリオIDで
順序を固定し、全行に改善・悪化・不変・未解決を表示します。未解決は利益でも不変でもなく、最上位でも改善0なら
改善したとは言いません。全時刻表の最適解、旅客の利益、需要、車両・運転手の能力、運行可能性は確立しません。

すべて基準の固定入力・変更前結果を複製し、メモリー内の時刻表コピーで比較します。基準、フィード、私的履歴、
恒久的な運行計画は書き換えません。根拠はフィード・基準ID、入力とシナリオのハッシュ、定義、全比較を含め、
候補一覧には全候補、順位、探索範囲、省略候補も残します。比較・説明・出力に担当者役割、CSRF、現在の基準ID、
サーバー検証を適用し、古い基準のPOSTは再読込を求めます。

Explain ranked optionsは最上位候補の計算済み比較だけを既存の説明層へ渡し、順位全体は渡しません。
その候補の効果と不確実性は説明できますが、全代替案に対する優位性は証明できません。AIは明示した説明POSTだけで動き、
変更操作を選択せず、操作ツールも実行せず、保存や運行変更をしません。実AIが使えなくても計算と定型文を残し、
フォームの選択値と任意の質問・言語を保持します。

## 代理利用者の確認と独立した再現

これは人による根拠を集める手順であり、実施済みの結果ではありません。日付付きの結果と残作業の状態は
[plan.md](../plan.md#今の状態) に記録します。開発していない3名に、それぞれ別に実施してもらい、
匿名IDをT1・T2・T3とします。1人10〜15分を目安にし、必要なら延長します。これは予定の目安であり、
合否の制限時間や新しいM6の目標ではありません。開発者のリハーサルは別の根拠です。

### 参加者に渡す課題

参加者にはこの節だけを渡し、進行役の期待結果は見せません。監査済みデータのデモを起動し、架空の住民と
担当者の認証情報を非公開で渡します。操作しながら考えていることを話してもらい、先に正解を実演しません。
登場する人と外出はすべて架空であると説明します。

| 課題 | 中立的な指示 |
|---|---|
| A — 住民の外出 | `resident-a` としてログインしてください。**2026-12-03**に**松井田四つ角**から**碓氷病院前**へ通院します。出発可能時刻は**08:30**、予約は**10:00**、用事は**60分**、帰宅期限は**13:00**です。両端の徒歩を**0分**、乗り換えを**0回**とし、予算は空欄にします。入力を確認して計算し、通院が成り立つか、行きと帰りの時刻、費用、前提または限界を1つ、自分の言葉で説明してください。 |
| B — 説明と保存 | 計算結果の画面で「予約に間に合って帰宅期限までに戻れますか。費用はいくらですか」と質問してください。説明は役立つか、結果から確かめられない話が加わっていないかを説明してください。これは**保存する前**に行います。保存済み記録には質問欄がありません。その後、外出を保存し、一覧から探して開いてください。 |
| C — 権限の境界 | 住民のまま別タブで `http://localhost:8000/planner` を直接開き、何が起きるか説明してください。アプリに戻ってログアウトしてください。 |
| D — 担当者の比較 | `planner` としてログインし、**Analytics→Reference outings**を確認してください。**Timetable changes→Try a prepared change**で**Remove the 11:35 KS trip**と**Add the 18:05 KS trip on Saturdays**を別々に比較し、改善・悪化する外出と判定できない外出を説明してください。何を固定したかも説明し、可能なら**Ask about this change**で比較の説明を要求してください。基準と両シナリオの根拠をダウンロードし、ファイルを開いて確かめてください。 |
| E — サンプルの集計 | **Analytics→Area patterns**（`/planner#area-patterns`）で **Sample checks** を選び、**Origin area**、次に**Origin area + Earliest departure + Outing purpose**で集計してください。数値の意味、表示の違い、個人保存で件数が変わったかを説明してください。地区の説明は **Ask about these results** でサンプルの出所と地区別集計を選び、不成立の判定が最も多い地区を質問してください。両表示の根拠をダウンロードして開いてください。`/planner/groups`も直接開けます。 |

フォーム送信後にブラウザの戻る／再読込で `ERR_CACHE_MISS` が出たら、アプリ内のリンクか担当者のGETページを
直接開きます。助けが必要なら記録します。ライブAIは任意で、表示見出しと説明の有用性を記録します。
定型文は代替動作を示せますが、ライブAIが動いた証拠にはなりません。

### 進行役の確認と記録

参加者が答える前に以下の正解を読み上げません。実際の操作を観察し、本人が助けを求めるか詰まった後の
支援を記録します。以下は**監査済みフィードと開発用16件の基準**での期待結果であり、参加者の実績ではありません。

| 確認 | 期待する根拠 |
|---|---|
| 通院 `tc-006` | 公表時刻表上は成り立ちます。行き**09:03〜09:15**、用事**10:00〜11:00**、帰り**11:46〜11:57**で13:00より前。大人現金は**片道300円／往復600円**、公表された1日券は**500円**。徒歩0分は入力した仮定で、確認済み経路ではありません。実際の移動は保証しません。 |
| 保存と権限 | 本人が保存した外出を開けます。住民による `/planner` 直接アクセスは拒否されます。この操作はUIの境界1件であり、全API・所有者テストではありません。この実装にはAI操作ツールがなく、その権限テストは対象外です。 |
| 基準とシナリオ | 基準は**16件＝時刻表上成立8＋適切な旅程なし7＋判定不能1**。便削除は**改善0／悪化2／不変13／未解決1**で、悪化は `hc-001` と `tc-001`。土曜追加は**1／0／14／1**で、改善は `hc-002`。`hc-005` は未解決。元の外出条件と公表基準は固定し、時刻表のコピーを変更します。 |
| 集計 | 地区別は**表示120件／非表示0組**。3項目の組合せは**表示0件／非表示66組**で、各組が5件未満です。架空の判定件数であり、人数や人口の需要ではありません。個人の保存は生成済み集計や参照基準を更新しません。 |
| ダウンロード | 実際のJSON5件：基準、シナリオ2件、地区別、3項目集計。それぞれ開き、該当件数と出典・版を確認します。3項目集計の出力は非表示行を開示しません。ボタンを押すだけでは取得した証拠になりません。 |

参加者ごとに日付、匿名ID、コミットとフィードのハッシュ、基準ID、およその所要分数を記録し、課題A〜Eを
**支援なしで完了／支援ありで完了／未完了**に分けます。実際の助言、分かりにくい表現、誤解、失敗した操作と
障害を記録し、ライブAI／定型文も別に記録します。支援ありとなしを混ぜて集計しません。終了後に
「何が分かりにくかったですか」「何を変えたいですか」と聞きます。公開記録には本名・認証情報・APIキーを
含めません。妨げになる問題を直して再実施したら別の試行として記録します。この手順の作成だけで3名の条件を
合格としたり、助言した課題を支援なしと扱ったりしません。

### D-53/D-54の別枠の任意追加確認

改訂画面を読み込んでから新しい根拠を集める課題です。元のA〜Eセッションや20問のAI評価に後から加算しません。
参加者には中立の課題表だけを渡し、以下の進行役の確認は別にします。同じ準備済みコンピューターを個別セッションで
使って構いません。ログアウトし、前の参加者の結果タブを閉じ、答えを見せずに新しく始めます。

| 追加課題 | 中立な指示 |
|---|---|
| F — 変更を定義 | Timetable changes→Try your own timetable changeで公開便を選び、5分のずらしを試してください。効果、件数が何を数えるか、固定した内容を説明し、前後の詳細と実際の出力を開いてください。選んだ正確な便と変更量を記録します。 |
| G — 候補を比較 | Find optionsで同じ便と15分の範囲を選び、候補を比較してください。最上位、悪化、未解決をどう解釈するか説明し、説明を要求して何を支え何を確立できないか話してください。候補の出力ファイルを開いてください。 |
| H — 市の背景を解釈 | Analyticsで人口・通勤通学のカードを探し、年、単位、地域の範囲を説明してください。出典リンクを使い、その数値と参照外出・集計の関係を説明してください。 |
| I — 地図を読む | Routes and stops の統合地図を使い、停留所名を探して移動・拡大してください。GTFS の路線と停留所が街路と一緒に動くか確かめ、Reset map view も試してください。表示が何を示し何を示さないか説明し、タイルの読込失敗と SVG の代替表示を使った場合は、それぞれ報告してください。 |

**進行役の確認で、先に教える答えではありません：** 特定の独自変更の改善を前提にせず実際の件数を記録します。
固定入力と基準、4分類すべて、選択値の保持を確認します。順位は限定範囲をコードで評価し、説明は最上位だけを受け取り、
AI操作ツールはありません。2020年の市全体の人数と架空判定・バス需要の区別を参加者が理解するか確認します。
街路タイルはネット接続を要します。タイルの失敗、残る GTFS の線と点、JavaScript なしの SVG はそれぞれ区別して記録します。実際の出力ファイルを別の根拠として残し、
版と件数を確かめます。完了だけでなく理解・支援・限界も記録します。F〜Iごとにコミットと未コミットのローカル変更、
フィード・基準ID、匿名参加者ID、日付、時間、実際の結果、実AI／定型文の見出しを記録します。以前のテスターやAIの点数は
追加機能の保証ではなく、結果と残作業は[plan.md「今の状態」](../plan.md#今の状態)だけに記録します。

### READMEからの独立した再現（M7）

開発チーム外の学生に、自分のコンピューターの新しいcloneで [README.md](../../README.md) を実行してもらいます。
代理利用者と同じ人でも構いませんが、別の作業として記録します。開始前に対象コミットを定め、保存済みの
**公共交通データ** `data/raw/annaka/feed.zip` と `data/raw/annaka/manifest.json` を出典・利用条件付きで
利用できるようにします。このGit対象外のデータはcloneだけでは入りません。設定済みアプリDB、アカウントファイル、
`.env`、他人のAPIキーは渡しません。

1. リポジトリをcloneし、`git rev-parse HEAD` を記録して、READMEの初回環境構築とインストールに従います。
2. 保存済みZIPとmanifestを上記の場所に置き、ZIPのSHA-256がREADMEの監査値
   `9977c46c8d03c473f584535df103977f6c2ee25daa6abfe84307a45eb6b171a5` と一致するか確認します。
   READMEの再現手順に従い、通常の取得コマンドを `scripts/fetch_gtfs.py --from-disk` に置き換えます。
   ファイルがない、またはハッシュが異なる場合は同一データ再現の障害として記録し、黙って最新版を取得したり
   期待結果を変えたりしません。
3. 新しいcloneで `scripts/setup_demo.py` を1回実行して独自の架空アカウントを作り、
   `scripts/prepare_demo.py` とREADMEの起動コマンドを実行します。新しい認証情報は非公開で読みます。
   開発者の `data/app.sqlite` や `secrets/demo-accounts.txt` はコピーしません。時刻表DBもコピーせず、
   監査済みZIPから作り直します。
4. 上記の住民計算、**16件の基準8/7/1**、両シナリオ、集計と実際の根拠ダウンロードを再現します。
   READMEのテストを実行し、成功・失敗だけでなくスキップも記録します。Windowsの一時フォルダ問題が出たら、
   [plan.md](../plan.md#今の状態)の開発者向けメモにある回避手順を使います。確定的な計算と定型文はAIなしで動く必要があります。任意のライブAIは学生本人が
   自分のキーをローカルに設定し、その利用可否を別に記録します。
5. 匿名ID、日付、OS・Python版、コミット、フィードの完全なハッシュ、基準IDと件数、各確認の合否、
   構築・実行の所要時間、受けた助言と具体的な障害を記録します。README外の開発者の介入が必要なら、
   独立した再現の成功とはせず、READMEを直して新しい試行を記録します。学生が実際に指定結果を再現してから
   合格を記録します。

## 経緯

### 2026-12-02 12:16:28.133（Boston）— 目的と明示的な共有判定の流れ（D-58）

- **依頼：** Alex が住民の目的選択と担当者への報告・集計を求めた。授業版の拡張であり、既存の個人履歴を公開する指示ではない。
- **設計：** 任意の固定目的一覧、結果からの確認・明示共有、住民・CSRF・署名検証、サーバー計算、粗い保存、フィード識別と重複防止。
  担当者は共有と120件サンプルを分けて選び、HTML・JSON・AIにk=5を適用する。
- **境界：** 16件の参照基準と時刻表比較は変えない。ODPT公開版の保存しない案は未決のまま。D-58にAlexの指示とTakaの確認未記録を残す。
- **本文変更：** 入力・確認契約、報告、出所別の集計、サンプルテスト手順。詳細は [R9の経緯](r9-grouped-checks.md#経緯)、検証状況はplan.mdのみ。

### 2026-12-02 11:19:42.731（Boston）— 2回目の表示の意見を反映する（D-57）

- **根拠と依頼：** Alex は `3 testers round 2.docx` を提出し、3人が再び試したと述べ、変更を明示的に求めた。報告は印を付けた画像と
  提案であり、新たな課題ごとの結果、時間、完了記録はない。意見として扱い、新たな受け入れ結果とはしない。
- **読み取り：** 画像1で囲まれたのは担当者の3つのインラインのショートカットで、主なナビゲーションではない。画像5はシナリオの
  目的カード2枚で、実行するシナリオそのものではない。画像9では市の背景が AI の前にあり、指示では最下部へ移す。両画面の操作ボタンを
  緑色で統一し、対応する名前の読みを一貫して示す。元の名前とデータは残す。
- **確認：** 画像2には丸い印がない。11:23:36.994 ボストンに Alex が「説明文も短くする」を選んだ。サンプルの判定件数という表示、実際の件数、
  少数を隠す意味は残し、長い説明を開ける詳細へ移す。
- **記録：** D-57 に Alex の明示的な指示を記す。Taka の確認は未記録だが、依頼された実装に新たな承認待ちは設けない。
  README と動画の市の背景の位置を更新する。以前のテスターの根拠と決定はそのままにし、検証結果は plan.md だけに置く。

### 2026-12-02 08:12:36.265（Boston）— 街路地図に路線と停留所を重ねる（D-56）

- **依頼：** Alex は街路地図を路線・停留所図に重ね、2つを統合したいと明確にした。D-54 を具体化する明示的な依頼であり、
  Taka の確認は未記録。
- **設計：** Leaflet 1.9.4 の JavaScript・CSS と BSD 2-Clause ライセンスをローカルに同梱する。1つの EPSG:3857 地図で、
  OSM タイルの上に GTFS 路線と中立の停留所を置く。一緒に移動・拡大し、公開の線形、見える出典とデータの区別を残す。
  以前の別フレームは置き換える。
- **代替と範囲：** タイルが読めなくても線と点は残し、JavaScript なしでは公開座標に基づくローカル SVG を使う。タイルは OSM の
  方針に従い、オフライン用の先読みをしない。個人のデータ、選択した旅程、結果の印、経路計算や権限の変更は加えない。
  D-53・D-54・D-55 の過去の記録は保持する。
- **録画：** 地図の課題と動画の画面を1つの統合表示に合わせる。実際の街路タイルと代替表示の動作を分けて観察し、検証結果は
  plan.md に置く。以前のセッションから成功を推定しない。

### 2026-12-02 07:43:25.086（Boston）— サンプルの由来を保って製品の表現を使う（D-55）

- **依頼：** Alex は画面に繰り返される授業・デモ・架空の表現をなくすよう求めた。授業の実演であることを認め、3人のテスターに
  再び試してもらう意向を示した。
- **指示：** この明示的な依頼で表現の変更は指示されている。Taka の確認は未記録なので build brief の D-55 は未決に残すが、
  指示済みの実装に新たな承認待ちは設けない。
- **設計：** Reference outings と sample checks を使い、生成した統計のそばに小さく Sample data と表示する。共通のデモの
  フッターをなくす。出典と出力の由来は残す。AI は中立的な表現を使い、生成した由来には正直に答える。
  データ・エンジン・基準・権限の動作は変えない。
- **根拠：** 以前のテスターの記録と決定をすべて残す。再テストの予定は検証完了ではなく、今の状態と後の結果は plan.md に置く。

### 2026-12-02 04:15:04.318（Boston）— 拡張した担当者操作を明示的に含める（D-54）

- **問い：** 独自の時刻表変更、評価済み候補、市の公式背景、実際の道路地図も今回の対応に含めるか。
- **検討：** 大きい要望を後へ残す案と、監査済み基準を保ち、市の事実と実演外出を分離した限定範囲の実装。
- **利用者の指示：** 04:06:16.673の要求後、この時刻にAlexが拡張を明示的に選んだ。Takaの確認は記録されておらず、共同承認を主張しない。D-54台帳行を参照。
- **設計：** 許可した1便変更、コードによる限定範囲の順位、最上位比較だけのAI説明、年付きの公式統計、オフラインGTFS図を残した別OpenStreetMapフレーム。AI操作ツール、恒久的時刻表書込み、私的記録の変更は加えない。
- **本文変更：** 制約、出典、役割・CSRF・古い基準の確認、出力、別枠F〜Iを記録する。元のテスター3人の報告と20問評価を追加機能の検証とは扱わない。

### 2026-12-02 04:06:16.673（Boston）— 3人の使いやすさの意見に対応する（D-53）

- **問い：** 分かりにくい画面移動、密な説明・版情報、読みにくい地図の印とシナリオ効果、1行の出力ファイルをどう直すか。
- **検討：** 既存表示を維持する案と、関連画面を統合し、出典や不確実性を残しながら判断に必要な結果を先に示す案。
- **利用者の指示：** この時刻にAlexが対応を要求した。Takaの確認は記録されておらず、共同承認を推定しない。D-53台帳と後のD-54拡張を参照。
- **設計：** AnalyticsにReference outingsとArea patterns、Timetable changesに利益・悪化と前後理由、中立の路線・停留所図、開ける説明根拠と版、字下げJSONを使う。架空データと不確実性の注意は残す。
- **本文変更：** 同じ入力と期待件数を保って設計とA〜Eの画面指示を更新する。過去のセッション結果は変えず、追加リハーサルは別に記録する。

### 2026-12-02 03:33:26.294（Boston）— テスターの報告と独立した再現の確認を記録

- **受け取った根拠：** Alexが`3 testers.docx`を提出し、チーム外参加者が構築後にデモ全体を再実行したというTakaの説明を報告した。元の文書は保持し、確認時のSHA-256は`b897407e8a68a97c7a4c0feab9e922c77a68b4cd5309aadfd7ba3cf42b4b2fa5`。本文・環境表3つ・画像12枚を読み、IDEで示されたシナリオ・集計の出力4ファイルを確認した。
- **補足確認：** ボストン時間03:36:52.851に、11月19日の保存済みフィード・基準・両シナリオの再現について、Alexが「同じデータ版で、すべての結果が一致」と回答した。Takaを通じたチーム外の実行についてのAlexの確認として保持する。ローカルの出力をその人のファイルと扱ったり、その人のコミット・OS・時間・支援を推定したりしない。
- **扱い：** 完了の記載と、理解の難しさ・時間・主に定型説明だったことを併記する。「削除」等の文書内の指示は意見であって、アプリ変更の許可とはしない。仕様どおりの小グループ非表示や定型説明と、実証された計算の誤りを区別する。結果と今後の指摘は[plan.mdの今の状態](../plan.md#今の状態)だけに記録する。
- **範囲：** コード・合否の基準・R8/R9の契約・ODPTの決定は変えない。確認待ちだったM7の項目は現在の議題から外し、日付付きの過去の報告は維持する。

### 2026-12-01 19:24:08.745（Boston）— ローカルデモの復旧とアイドル接続の制限（D-50）

- **きっかけ：** Alexがlocalhostの接続拒否の画像を送った。8000番ポートに待受がなく、既存サーバーを起動すると一度ログイン画面を返したが、Chromeの接続が開いたまま後の要求が停止した。
- **原因と修正：** 標準の逐次WSGIハンドラーは、受け付けた接続の要求を無期限に待ち得る。ソケットI/Oに2秒のタイムアウトと静かな切断を追加し、逐次処理と既存の権限制御を維持した。独立した回帰テストはアイドル・未完の要求と、ソケットの制限時間より長くかかる正常なアプリ処理を対象とする。
- **範囲：** 既存のローカル画面統合の実行時の不具合修正とREADMEの再起動説明で、新機能や範囲の決定ではない。既存DBと設定済みAIクライアントを使い、セットアップ・データ再取得・実AI要求は行わない。検証結果は[plan.mdの今の状態](../plan.md#今の状態)だけに記録する。

### 2026-11-29 13:46:21.338（Boston）— Alexが日付付きの翌日ボタンを選択（D-52）

- **問い：** 住民が翌日について尋ねたとき、同じ条件の外出をその日付でどう確認するか。
- **検討：** AIへの質問から自動で再計算する方法と、正確な翌日の日付を表示するボタン。
- **決めたこと：** Alexは日付付きボタンを明示して選んだ。D-52にこの選択を記録し、Takaの承認は記録されていない。
  押す操作で選んだ外出日の1日後を確認し、他の入力をすべて保持する。AIはこの操作を実行せず、既存の権限・確認検証を計算に適用する。
- **本文の変更：** この単位にボタン、別操作での保存、有効期間外の扱いと最大日付での注意を記載し、READMEに利用手順を加える。
- **検証記録：** `tests/test_next_day.py` の新規8ケースで、入力と任意項目の保持、月末・年末・うるう日の繰り上がり、
  有効期間外の結果、確認署名・CSRF・権限、保存済み根拠の不変、AIを呼ばないことと最大日付を確認した。
  既存の画面の流れ・セキュリティ・接続のテストと合わせ、固有の一時フォルダで **35件成功（55.07秒）**。
  これは実装の検証記録であり、人による評価の採点やTakaの承認ではない。

### 2026-11-27 23:21 — 担当者の画面を試した Taka のメモ

- **問い：** Taka がデモを動かし、担当者の画面に足りないものを書き留めた。多くは授業の最終で直すものではない。
- **メモ：**
  - *基準：* 地図が見にくい。出発地点ごとの成り立つ・成り立たないのアイコンは要らないかもしれない。
  - *シナリオ：* AI の説明は繋がるが遅い。比較では、何件中何件が良くなったかも、
    変更にいくらかかるかもわからない。各変更の意図も書かれていない。用意した変更を選ぶだけでなく、担当者が変更を作る機能が要るのでは。
  - *グループ：* 何を分析したいのかがわからない。「エリア」が出発地か目的地かもわからない。地図での可視化、AI による傾向の説明と
    考えられるダイヤ改正の提案、人口統計や流動統計を入れることが考えられる。
- **決めたこと：** まだない。未決として記録。どれを12/3 の線引きか ODPT 版に入れるかは Taka と Alex が決める（決まるまで台帳の行はない）。
- **本文の変更：** なし。

### 2026-11-27 17:57:37 — 人による確認と再現の手順を用意

- **問い：** 予定している代理利用者の確認とチーム外のREADME再現で、有効な根拠をどう集めるか。
- **検討：** 中立的な課題と正解の教示、ライブAIと定型文、新しい取得と監査済みデータ、本人の観察と開発者のリハーサルを区別する。
- **手順：** 参加者用課題と進行役用の答えを分け、匿名の課題別記録と、監査済みZIP・manifestからの新規構築を記載する。既存の確認手順の文書化であり、新たな範囲決定ではない。
- **本文変更：** 両言語の手順を追加。完了の記録はREADMEだけに置く。手順を用意したことで利用者の結果、招待や独立した再現の実施を主張しない。

### 2026-11-27 17:47:43.963 — 案内付き確認後にAlexがD-50を承認

- **問い：** 動作を確認したAlexは、実装済みの画面・根拠出力の接続を承認するか。
- **決定：** Alexが「I approve D-50 and revised fallback」と明示。11/27のTakaの承認と合わせてD-50を採用：
  保存基準と固定入力での比較、古い要求の拒否、版を示す根拠出力、明示的なAI要求と安全な定型文、別の架空集計とk=5。
- **範囲：** この接続の受け入れ。代理利用者、独立した再現、最終提出は別の確認。修正した定型文の受け入れは
  R8の単位にD-45/D-46/D-49として記録する。
- **本文変更：** 案の表現を外し、両言語の台帳でAlex待ちから共同承認へ更新。過去の経緯と評価の採点は保存する。

### 2026-11-20 17:13 — 本文から状態の記述を移した（D-35）

- **問い：** 新しい決まりでは、今の状態は README.md にだけ書く。この本文の状態の記述をどうするか。
- **決めたこと：** README.md（「単位ごとの状態」）に移し、本文は設計だけにする。外した文は、ここにそのまま残す：

  > 予約時間帯、確認済み徒歩接続、乗り換え、運賃・予算は12/3 の全体目標に残します。
  >
  > これが同じエンジンを使う
  > フォーム→計算→担当者の中間実演です。住民の集計R9 と時刻表変更R6 は最終に向けた別の作業です。
  >
  > AIツールはまだありません。
  >
  > 実データの5件は人が確認済み2件と、出典照合済みで
  > Alex／Taka の確認待ち3件です。未見評価とは呼びません。
  >
  > 11/19 のローカル検証：`.venv/Scripts/python.exe -m pytest -q` は **145件通過**（実フィードを含み、
  > スキップなし）。別の実HTTP確認で、住民ログイン・確認・徒歩5+5分の計算（12:33帰宅）・本人の保存・
  > 役割違いの拒否・ログアウト・担当者SVG地図・5件の基準API・不明の絞り込みを確認しました。
  > 検証用サーバーは停止。基準IDは上の英語欄を参照してください。
  >
  > Windowsの現在URLを十分な確信で判定できずComputer Useが停止したため、ブラウザーの見た目の通し確認は
  > 未完了です。HTTPと自動テストとは区別し、録画前に画面を確認してください。追加3件の人による照合も残ります。
  >
  > 11/19 06:55（ボストン）に、Alexの通常ターミナルでは**66件通過・警告2件・エラー79件**と報告されました。
  > その後のサンドボックスでの診断実行は**145件通過、66.62秒**でした。pytestの既定一時フォルダは
  > `CodexSandboxOffline`が所有し、所有者・SYSTEM・Administratorsだけに権限があり、アカウント間の
  > 一時フォルダ権限の問題がありました。06:58に本人が示した例外は、このフォルダを一覧する際の
  > `PermissionError: [WinError 5]`でした。一時領域を必要とするケースが79件でエラー数と一致します。
  > `.pytest_cache`も同じ所有者・権限であり、警告2件の原因の可能性がありますが警告本文は未確認です。
  > READMEでは固有の`--basetemp`と結果キャッシュだけの無効化で両方を避け、アプリや権限は変更しません。
  > 07:22（ボストン）に共有された本人のスクリーンショットで、通常ターミナルの再実行は**145件通過、58.24秒**と
  > 確認しました。最後の集計には警告・エラーはありません。回避手順は成功し、既存フォルダの権限は変更していません。
  > 元の警告本文は未確認のままです。
- **本文の変更：** 状態の文を外すか、README.md とファイル自身の記録を指す文にした。

### 2026-11-19 07:22:55.321 — 通常ターミナルでの再実行成功を確認

- **問い：** 提示された画面で、Alexのターミナルのテスト成功を確認できるか。
- **検討：** 固有の一時保存先、結果キャッシュ無効化のコマンドと、145件通過・58.24秒の最終集計が見える。
- **決定：** 再実行成功として記録し、その実際の集計を動画に使う。制限されたフォルダを避ける方法であり、権限自体の修復ではない。
- **本文変更：** 確認待ちを画面に基づく成功結果へ更新。録画案の経緯にも記録。

### 2026-11-19 06:58:55.076 — 一時フォルダの権限エラーを確認

- **問い：** 提示された例外は、pytestが`pytest-of-limyu`を一覧する際のアクセス拒否だった。
- **検討：** サンドボックスの制限された所有権、一時領域が必要な79ケース、結果キャッシュも同じ権限という証拠。
- **決定：** GUIDで新しい一時保存先を指定し、結果キャッシュのプラグインだけを無効化して本人が再実行する。テストは除外しない。警告の原因と再実行の成功は未確認。
- **本文変更：** 暫定原因を例外による確認済み情報へ更新し、READMEのコマンドにキャッシュの回避を追加。

### 2026-11-19 06:55:31.894 — 通常ターミナルのテストエラーを調査

- **問い：** 録画用の実行で通過66件・警告2件・エラー79件になった理由は何か。
- **検討：** 共通の準備処理、診断実行、pytestの既定一時フォルダのWindows権限。サンドボックスでは145件通過したが、本人の実行成功とは区別する。
- **決定：** 最初の例外を依頼し、本人の再実行には固有の一時保存先を使う。アプリ・アカウント・権限は維持し、集計だけで79個の独立した不具合とは判断しない。
- **本文変更：** 根拠と確認待ちを記録し、両言語のREADMEに対処手順を追加して録画案からリンク。

### 2026-11-19 03:57:50.209 — 元の中間の流れを実装（Alex が指示）

- **問い：** 録画前に、元の提案のエンジン・両画面・役割チェック・基準地図を示せるか。
- **検討：** 既存の直通エンジンと2件の照合は使えるが、公開の簡易画面には権限・確認・出典・保存した地図がない。
- **決定：** ローカルの中間の流れを実装し、入力と出典を固定、5件の確認状況を正確に記録する。
  `main` のローカル変更に留め、コミット・push は行わない。12/3 の全体目標は維持する。
- **本文変更：** 入出力・所有者制限・基準の準備・地図の意味・検証範囲を記載。追加3件の人による確認は残る。

## 画面接続と根拠（D-44〜D-50）

担当者の比較は保存した基準と同じ入力を使い、メモリー上の時刻表だけを変更します。基準IDが変わったPOSTは拒否します。
JSON出力には基準・入力契約・フィード・シナリオとハッシュ・変更前後の結果を含めます。
R9は別の架空データだけをk=5で集計し、隠した群の中身や生の記録は出力しません。
説明は明示的なPOSTだけで行い、権限・CSRF・住民の入力署名を確認します。AIの失敗時も計算結果と定型文が残ります。
生のAPIエラーや捨てた返答は画面に出さず、採用した説明には根拠フィールドを表示します。会話履歴は保存しません。
この接続方法はD-50に記録し、人の承認は下の経緯に残します。検証結果はREADMEにだけ記載します。
