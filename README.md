# Life Without Driving

A local web prototype that checks whether someone without a car can make an outing and return the same day:
outward journey, time at the destination, and return journey. The first study area is Annaka, Japan.
**Code calculates. AI explains calculated results on request. A result means “works by the published timetable,” not a guarantee.**

English first; Japanese below. The class final is December 3. The current implementation and the final target
are separate: see the [build brief](docs/build-brief.md) and [plan](docs/plan.md).

**Midpoint recording (November 19):** [Watch or download the video](<1.125 Midpoint Video.mp4>)
(MP4, 4:21, approximately 65 MiB). The [risks slide](<Midpoint risks and limitations.pptx>) and
[recording script](docs/midpoint-video.md) are also included.

**Final recording guide:** [3.5-minute script and screen rundown](docs/final-video.md).

## The midpoint version (as of Nov 19)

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
  references, not held-out cases. See the [reference audit](docs/units/midpoint-reference-checks.md).

At the midpoint, transfers, fares/budgets, AI explanations, timetable-scenario comparison and R9 aggregation were not
implemented. The December 3 target retains those agreed class features. On-demand integration remains a
class stretch goal / ODPT feature; the app never books transport. Only the first failing reason is shown.

## Status by unit (Nov 27)

This README is the only place for current status ([build brief](docs/build-brief.md) §0). The units and their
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
| Usability + repeatability | Alex confirmed three testers are available on Nov 27 at 17:59:54.402 Boston. Their sessions and another student's same-snapshot README reproduction remain pending; Taka will facilitate the separate reproduction exercise (Alex, Nov 27 at 18:09:19.049 Boston). Use the [participant/facilitator protocol](docs/units/midpoint-workspaces.md#proxy-user-sessions-and-independent-reproduction). AI-assisted checks and the builder's rehearsal do not satisfy these human checks. |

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

## Review the integrated screens (Nov 26)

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

## Install and run locally (PowerShell)

Run from the repository root. Python is required. On a fresh checkout, create the environment and install the
project and test dependency; skip these first three lines if that environment is already prepared.

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install --upgrade pip
.\.venv\Scripts\python.exe -m pip install -e . pytest

.\.venv\Scripts\python.exe scripts/fetch_gtfs.py
.\.venv\Scripts\python.exe scripts/setup_demo.py
.\.venv\Scripts\python.exe scripts/prepare_demo.py --db data/lwd.sqlite --store data/app.sqlite
.\.venv\Scripts\python.exe scripts/serve.py --romaji --store data/app.sqlite
```

Open **http://localhost:8000/**. The server listens on `127.0.0.1`; stop it with **Ctrl+C**. This is a local
fictional-data demo, not a public deployment. The timetable database is `data/lwd.sqlite`; accounts, saved
fictional outings and the stored baseline use `data/app.sqlite`. Both databases are ignored by Git.

`setup_demo.py` creates `resident-a`, `resident-b` and `planner`. Generated passwords are written only to the
ignored local file `secrets/demo-accounts.txt`, not to terminal output. Open that file privately when signing in;
keep it out of screen recordings, screenshots, logs and Git. Run setup once: it refuses to replace existing
accounts or credentials. The passwords and account data are fictional and local.

`--romaji` adds romanized official kana readings for the class demonstration; it does not translate stop names.
Leave it off for Japanese names only. The command-line checker remains available:

```powershell
.\.venv\Scripts\python.exe scripts/check_outing.py outings/hc-001.json --romaji
.\.venv\Scripts\python.exe -m pytest -q
```

If using an existing `uv` workflow, `uv sync` and `uv run python ...` / `uv run pytest` are alternatives to the
environment commands above. Do not run the account-setup step again simply to switch launchers.

### Windows: pytest temporary-folder permissions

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

### AI explanation (optional, R8)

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

## Data snapshot and repeatability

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

## Architecture, map and permissions

```text
GTFS + manifest → data layer / timetable SQLite → daily timetable → journey engine
Outing files ────────────────────────────────────────────────────────┘
                                                     ↓
Resident confirmation → result / own saved outing     Stored planner baseline → map + table
```

Only the data layer reads or writes storage. The resident, command-line checker and baseline preparation call
the same journey engine. The UI displays structured results and code-written reasons; explicit explanation requests use the optional MIT Parley client with a fixed-text fallback.

The planner map is SVG rendered locally from GTFS stop coordinates and published `shapes.txt` geometry. It uses
no external map tiles or routing service and needs no network after data import. Published shapes appear as solid
lines. If a usable shape is absent, dashed lines connect the known stops in published sequence and are explicitly
labelled **schematic stop connections, not road geometry**. A missing coordinate breaks the line; the map does not
bridge that gap or assign a zero location. Unplaced results remain reviewable in the table. Lines show feed
coverage across service days, not the particular journey selected for a case. This is a geographic overview,
not a street map or a calculated walking route, and does not independently validate an outing.

The server uses the signed-in account to enforce resident/planner access and ownership for UI/API operations;
changing a URL or a submitted owner/role must not grant access. Sessions expire after eight hours. Tests cover
role and ownership boundaries, not just hidden navigation links. Scenario and explanation routes also enforce
roles and CSRF checks. The AI client receives prepared evidence and returns text; it has no action tools or
tool-execution loop. UI/API permission evidence therefore does not establish the proposal's literal AI-tool
test condition. Do not use real personal data.

## Sources and project documents

- [Annaka City route bus GTFS](https://api.gtfs-data.jp/v2/organizations/annakacity/feeds/annakashi-rosenbus/files/feed.zip),
  published by Annaka City through the GTFS Data Repository, **CC BY 4.0**. Includes the stop/route geometry used by
  the local map. Retain attribution when showing or deriving the map. Downloaded data are not committed here.
- [Annaka City's KS timetable](https://www.city.annaka.lg.jp/uploaded/attachment/21618.pdf), dated June 1, 2026,
  is the independent source for selected reference times. Its printed date differs from the GTFS version label;
  the [audit](docs/units/midpoint-reference-checks.md) records that distinction.
- Annaka City's [LL](https://www.city.annaka.lg.jp/uploaded/attachment/21625.pdf) and MS
  ([to Annaka Station](https://www.city.annaka.lg.jp/uploaded/attachment/21627.pdf),
  [to Matsuida](https://www.city.annaka.lg.jp/uploaded/attachment/21628.pdf)) timetables, dated June 1, 2026, are the
  sources for the hand-checked transfer case `outings/tc-001.json`.
- Fares: the GTFS `fare_attributes` and `fare_rules` (¥300 per boarding). The one-day pass (¥500) in
  `data/fare_passes.json` was entered by hand from the city's
  [transport guide](https://www.city.annaka.lg.jp/page/2441.html) (read Nov 24, 2026); recheck it before relying on
  the price.
- The selected feed has four routes; it excludes the Annaka Station–City Hall line and Usui line. A failed check
  is about this selected fixed-route service, not every possible car-free option in Annaka.
- AI explanation (optional): the MIT Parley API (https://parley.mit.edu/, MIT-managed; Claude models on Amazon
  Bedrock) through the official `anthropic` Python package (Apache 2.0 licence), installed only with `--extra ai`.
- Runtime: Python standard library and SQLite; development: pytest and Hatchling packaging. Claude Code and Codex
  have assisted development; the [prompt log](docs/prompt-log.md) records the collaboration history.
- [Build brief](docs/build-brief.md): needs, requirements, class and ODPT scope, and the decision register.
  [Plan](docs/plan.md): schedule, owners and hours.
  [Midpoint video](docs/midpoint-video.md): recording sequence. [CLAUDE.md](CLAUDE.md): repository working rules.

---

# Life Without Driving（日本語）

車を使わない外出について、行き・目的地での用事・同日中の帰りまでを判定するローカルの Web 試作です。
最初の対象は群馬県安中市です。**計算はコードが行います。「時刻表の上で行ける」という結果であり、保証ではありません。**
12月3日の最終目標と現在の実装は区別します。[開発の方針](docs/build-brief.md)と[計画](docs/plan.md)を参照してください。

**中間の録画（11月19日）：** [動画を再生・ダウンロード](<1.125 Midpoint Video.mp4>)
（MP4、4分21秒、約65 MiB）。[リスクのスライド](<Midpoint risks and limitations.pptx>)と
[録画用原稿](docs/midpoint-video.md)も含みます。

**最終動画のガイド：** [約3分半の原稿と画面構成](docs/final-video.md)。

## 中間発表の時点の版（11/19）

この節は中間発表で見せたものの記録です。今の状態は、下の[単位ごとの状態](#単位ごとの状態1127)を見てください。

- あんバスの GTFS を、出典・取得日時・SHA256・版・有効期間とともに SQLite に取り込みます。
- 架空の住民と担当者のローカルアカウント、サーバー側の権限確認、8時間のセッションがあります。
  架空の外出を本人用に保存でき、担当者は住民一人ひとりの保存した外出を見られません。
- 住民は停留所と条件を入力し、内容を確認してから計算します。結果・前提・出典の日付を読み、自分の外出として保存できます。
- 担当者は、前もって計算し版を保存した参照外出5件を、地図と表で見ます。住民の入力は必要ありません。
- 目的地1か所、直通の便、家側と目的地側で別々に与える徒歩時間を扱います。交通の時刻はすべて日本時間です。
  徒歩は入力した仮定であり、位置から計算した経路や実測値ではありません。
- **人の確認記録がある外出は2件です。追加3件は Codex が出典と独立に照合し、人の確認は未了です。**
  未見の評価用セットではありません。[確認記録](docs/units/midpoint-reference-checks.md)に根拠があります。

中間発表の時点では、乗り換え、運賃・予算、AI の説明、時刻表の変更比較、R9 の住民の架空データの集計はありませんでした。
合意した授業版の機能は12月3日の目標に残ります。オンデマンドは授業では余裕があれば、ODPT では対象です。
予約はしません。失敗した外出は最初の理由だけを示します。

## 単位ごとの状態（11/27）

今の状態を書くのはこの README だけです（[開発の方針](docs/build-brief.md) 0節）。単位とその要件は開発の方針の4節にあります。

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
| 使いやすさと再現性 | Alexが11/27 17:59:54.402ボストンにテスター3人を確保できていると回答。実際のセッションと、別の学生による同じデータ版からのREADME再現は未完了。独立した再現の進行はTakaが担当します（Alex、11/27 18:09:19.049ボストン）。[参加者・進行役の手順](docs/units/midpoint-workspaces.md#proxy-user-sessions-and-independent-reproduction)を使う。AIや開発者のリハーサルは、この人による確認の代わりにはなりません。 |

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


## インストールと起動

リポジトリのルートで、英語版「Install and run locally」の PowerShell コマンドを実行します。
初回だけ `.venv` を作り、プロジェクトと pytest を入れます。次に、データ取得、`setup_demo.py`、
`prepare_demo.py --db data/lwd.sqlite --store data/app.sqlite`、`serve.py --romaji --store data/app.sqlite`
の順に実行し、**http://localhost:8000/** を開きます。終了は **Ctrl+C** です。

`setup_demo.py` は架空の `resident-a`、`resident-b`、`planner` を作ります。パスワードは Git の対象外の
`secrets/demo-accounts.txt` にだけ書き、ターミナルには出しません。サインイン時だけ手元で確認し、動画・画像・ログ・Git に
入れないでください。既存のアカウントや認証情報を上書きしないため、セットアップを繰り返す必要はありません。

時刻表は `data/lwd.sqlite`、アカウント・本人の架空の外出・保存した基準結果は `data/app.sqlite` です。
どちらも Git の対象外です。サーバーは `127.0.0.1` だけで受け付けます。一般公開用の配備ではありません。
`--romaji` は公式の読みをローマ字にする授業デモ用の表示で、翻訳ではありません。省略すると日本語名だけです。

コマンドから1件を判定するには `scripts/check_outing.py outings/hc-001.json --romaji`、テストには `python -m pytest -q`
を、準備した環境の Python で実行します。既存の uv 環境では `uv sync` と `uv run` でも実行できます。

Windowsで多数の準備エラーが出て、最初の例外が`pytest-of-...`配下の`PermissionError`やアクセス拒否なら、
別のWindowsアカウント（開発用サンドボックスを含む）が一時フォルダを所有している可能性があります。
上の「Windows: pytest temporary-folder permissions」のPowerShell 2行を`Project`から実行し、
毎回新しい一時パスを作ってください。`--basetemp`は指定先が既存なら消去するため、プロジェクト・`data`・
Temp全体を指定してはいけません。一時保存先を新しくし、別アカウントが所有し得る`.pytest_cache`も避けるため、
その実行ではpytestの結果キャッシュを無効にします。すべてのテストは引き続き実行されます。アプリのサーバーは
別ターミナルで動かしたままにし、続く場合は件数だけでなく最初の例外を確認します。

### AI の説明（任意、R8）

説明には MIT の Parley API を使います（MIT の大学院生は月ごとの無料クレジットあり。D-45）。使わなくても、結果と決まった理由の文は必ず出ます。使うときは、
https://parley.mit.edu/ の「Parley API」でキーを作り、リポジトリの直下の `.env`（Git に入らない。キーはコミットも共有もしない）に上の英語版の3行を書き、
`uv sync --extra ai` で追加分を入れてから、英語版のコマンドで動かします。
担当者向けには、シナリオのコマンドに `--explain` を付けると、変更が参照の外出にどう効くかを説明します（P1、D-46）。AI がなければ決まった要約を出します。

## 再現と出典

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

データ層だけが保存領域を扱い、住民・コマンド・基準結果の作成は同じ判定エンジンを使います。
説明ボタンは任意のMIT Parleyを使い、使えない場合はコードの定型文を出します。地図は GTFS の停留所座標と `shapes.txt` をローカルで SVG にしたもので、
外部の地図タイルや経路検索は使いません。公開された形状は実線で描き、使える形状がない場合は、座標のある停留所を
掲載順に結ぶ破線を「停留所の模式的な接続であり、道路形状ではない」と明記します。座標が欠けたところは線を切り、
その間をつないだり位置0にしたりしません。地図に置けない結果も表で確認できます。線は運行日をまたいだ収録路線の範囲であり、
その外出で選んだ経路ではありません。道路地図や計算した徒歩経路ではなく、地図だけで外出の正しさを確認したことにはなりません。

権限と本人確認は、サインインしたアカウントに基づきサーバーで行います。URLや送信した役割・所有者を変えても、
他人の記録を取得できないことを UI/API のテストで調べます。シナリオと説明の経路にも役割制限とCSRF確認があります。
AIクライアントは用意された証拠から文章を返すだけで、操作ツールやその実行処理はありません。したがってUI/APIの証拠をもって、
提案書にあるAIツール権限テストが通過したとは言えません。
実在の個人情報は使いません。

あんバス GTFS と地図の元データは安中市公開、GTFS データリポジトリ経由、**CC BY 4.0** です。
地図を表示・加工する際も出典を残します。取得したデータはこのリポジトリにコミットしません。
市の KS 時刻表 PDF は2026/6/1現在で、GTFS の版名とは日付が違います。乗り換えの手での確認（`outings/tc-001.json`）には、市の LL・MS の
時刻表 PDF（2026/6/1現在）も使いました。運賃は GTFS の `fare_attributes` と `fare_rules`（1回300円）から出します。1日券（500円）は
市の[公共交通のご案内](https://www.city.annaka.lg.jp/page/2441.html)から手で `data/fare_passes.json` に書きました（2026/11/24 に確認）。
使う前に値段を確かめ直してください。対象4路線には安中駅−市役所線と碓氷線は
含まれず、判定できない他の交通手段まで否定する結果ではありません。

実行は Python 標準機能と SQLite、開発は pytest と Hatchling を使います。Claude Code と Codex の開発支援は
[プロンプト記録](docs/prompt-log.md)に残しています。資料と出典のリンクは上の英語版にあります。
