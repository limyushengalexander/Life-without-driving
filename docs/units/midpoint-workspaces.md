# Unit: midpoint workspaces, access and baseline

Current contract: midpoint workflow plus the D-42/D-43 input extensions and D-50 screen integration. Related requirements: R2–R5 and R7; accounts cross both workspaces.
Reference evidence and the feed audit are in [midpoint-reference-checks.md](midpoint-reference-checks.md).

## Input and output

The frozen midpoint contract is version `1` in `engine/inputs.py`: `outing_id`, a `YYYY-MM-DD` service date,
`origin`, one `destinations` item containing `stop` and `activity_min`, `earliest_departure`, `return_deadline`,
`walk_home_min`, `walk_dest_min`, and `max_transfers`. Times are `HH:MM` on the same Japan-local day. Activity
is 1–1440 whole minutes; each supplied walking duration is 0–240 whole minutes. The form offers 0/5/10/15
minutes per end. Missing walking values default to zero explicitly; missing timetable data does not.
The form offers zero or one transfer each way (D-42), an optional destination `appointment` and optional `budget_yen` (D-43). Blank appointment/budget fields are omitted; a zero budget remains zero. Unknown stops and dates outside the feed reach the engine
and return `unable_to_determine`. Invalid structure, dates or negative durations are validation errors.

Walking durations are assumptions, used in both directions, not calculated distances or verified paths.
The accepted extensions preserve midpoint fields. Fixed appointments, one transfer per direction and published fares/budget use the existing engine; checked street walking is outside this contract. Unrecognized or misspelled condition fields are rejected rather than ignored.
Explicit reference metadata containers are retained alongside fixture inputs and never used as calculated answers.

The engine returns one of the three existing outcomes with a reason, outward/activity/return details and
assumptions. Web and prepared-baseline results attach `data`: source URL, licence, retrieval timestamp,
service validity, feed ID/version and SHA-256. The core engine remains independent of storage.

## Resident and planner workflow

1. A fictional resident signs in, selects stops and outing conditions, and reviews a confirmation page.
2. Confirmation is bound to the input with a session-specific signature. Changing conditions requires review
   again. Calculation calls the existing engine; saving recomputes and stores the server's result.
3. The resident can list and reopen only that account's saved fictional outings.
4. A planner signs in to inspect a separately prepared, versioned reference baseline, outcome counts,
   status filters, a geographic map and the underlying case table.

`scripts/prepare_demo.py` validates and calculates the outing files through the same engine. The data layer
stores a snapshot identified by a content hash of contract version, full feed provenance, inputs and results.
Reading a planner page never recomputes or changes it. An identical preparation returns the same snapshot;
changed content creates another snapshot and preserves previous versions. A resident save never changes
this baseline. Grouped resident submissions (R9) and timetable scenarios (R6) are separate units.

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

## Map and source contract

The offline SVG uses the selected feed's real stop coordinates and published GTFS shapes. If a feed has
no complete shape, stop-to-stop schematic lines are labelled as such. Missing coordinates are omitted,
never replaced with zero. A stop name uses a representative published pole; it is not a home location or
a walking connection. Outcome markers represent reference checks, not residents or population demand.
Published route geometry is context across service days, not a claim that every route runs for every case.

The selected source is Annaka City's four-route An-bus GTFS, CC BY 4.0. The Nov 19 snapshot has feed ID
`9977c46c8d03`, valid 2026-05-15 through 2027-03-31. Its full hash, retrieval timestamp, official PDF
cross-check and revision-label discrepancy are recorded in the reference audit. Coverage excludes the
Annaka Station–City Hall and Usui lines, and does not assess Anna-car. No street basemap is downloaded.

## Verification

Tests cover validation; source metadata and missing coordinates; immutable snapshots; shape/schematic
map output; sessions, expiry, forged tokens, CSRF, role restrictions and saved-record ownership; and the
full confirm → calculate → save → planner read path. Real-feed reference checks cover the five documented
outings in the [reference unit](midpoint-reference-checks.md). None of these five is claimed as held out. See README for the reproducible run commands.

## Integrated screens and evidence (D-44–D-50)

Planner scenarios use the stored baseline’s inputs and before-results, apply the selected predefined change to
an in-memory timetable copy, and compute after-results. POSTs carry the baseline ID; a changed baseline requires
reloading. The four labels retain the R6 engine meaning. Downloads are JSON containing the baseline ID, contract,
feed provenance, fixed inputs, scenario definition and hash, and complete before/after results.

The R9 screen groups only the generated fictional dataset with k=5. Exports contain shown groups, the count of
hidden groups, feed provenance and a source hash, never the suppressed groups or raw records. Private resident
saves do not update these demonstration counts. Group selectors permit the existing dimension combinations.

Resident explanation requests carry the same signed confirmed input as calculation. Planner explanation requests
use either the computed comparison or the stored baseline plus optional grouped results with small groups suppressed. All require session
roles and CSRF. AI runs on explicit POST only; code-calculated results remain visible with fixed text on failure.
Raw provider errors and rejected answers are not rendered. Evidence field paths are shown for accepted answers;
no claim is made that these checks prove the whole explanation correct. Questions do not persist chat history.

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
| D — Planner comparison | Sign in as `planner`. Review the baseline, then separately compare **Cut the 11:35 North Shuttle (KS) trip** and **Add the weekday 18:05 KS trip on Saturdays**. Explain which outings are helped or harmed and which results cannot be resolved. Explain what is being held constant. Request a comparison explanation if available. Download the baseline evidence and each scenario's evidence, and open the files to check what they contain. |
| E — Fictional groups | Open `/planner/groups`. First group by **area**, then by **area + time band + purpose**. Explain what the numbers represent, what changes between these views, and whether saving your resident outing changed these counts. For an area explanation, return to **Baseline**, select **area** under **Include grouped fictional checks**, and ask which area has the most unsuccessful checks. Download and open the grouped evidence for both grouping views. |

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

現行の契約：中間の流れにD-42/D-43の入力とD-50の画面接続を加えます。R2〜R5・R7 と両画面の権限に対応します。出典と外出の照合は
[midpoint-reference-checks.md](midpoint-reference-checks.md) を参照してください。

## 入出力

中間の入力は `engine/inputs.py` の版 `1`：`outing_id`、運行日 `date`、`origin`、1件の
`destinations`（`stop`、`activity_min`）、`earliest_departure`、`return_deadline`、
`walk_home_min`、`walk_dest_min`、`max_transfers` です。日付は `YYYY-MM-DD`、時刻は同じ日本の
暦日の `HH:MM`。用事は整数1〜1440分、各端の徒歩は整数0〜240分で、画面の選択肢は0/5/10/15分です。
省略した徒歩は明示的に0分としますが、時刻表の欠損は0にはしません。乗り換えは片道0または1回（D-42）、予約時刻と予算は任意（D-43）です。
未知の停留所や有効期間外はエンジンが「判定できない」を返します。不正な日付や負の分数は入力エラーです。

徒歩は往復に使う仮定であり、計算した距離や確認済み経路ではありません。予約時刻・乗り換え・運賃と予算は既存のエンジンに渡します。予約と予算の空欄は省略し、0円の予算は保持します。
未対応や不明な条件項目は無視せず拒否し、明示した照合用メタデータだけを保持します。期待結果を計算には使いません。
エンジンの3種類の結果・理由・行き／用事／帰り・前提に、画面と基準の結果では `data` として
出典・利用条件・取得日時・有効期間・フィードID／版・SHA-256 を付けます。エンジンは保存領域を読みません。

## 画面の流れ

架空の住民がログインし、条件を入力・確認して計算します。確認時の条件をセッションごとの署名に結びつけ、
変更したら再確認します。保存時もサーバーで再計算し、本人だけが自分の外出一覧と結果を読めます。
担当者は別に用意した基準の件数・絞り込み・地図・表を閲覧します。

`scripts/prepare_demo.py` は同じエンジンで外出ファイルを一括計算し、入力契約・出典・入力・結果の
ハッシュで版を識別して保存します。担当者ページを開いても再計算しません。同じ内容は同じ版を返し、
変更時は以前の版を残します。住民の保存は基準を変更しません。住民の集計R9 と時刻表変更R6 は
別の単位です。

## 権限とローカル実行

`setup_demo.py` は住民2名と担当者1名の架空アカウントを作り、ランダムなパスワードをGit対象外の
`secrets/demo-accounts.txt` にだけ書きます。パスワードはソルト付きPBKDF2-SHA256、セッションは
8時間有効でトークンのハッシュだけを保存します。5分間に5回の失敗でそのユーザーのログインを制限します。
Cookie はHttpOnly・SameSite=Strict（HTTPSならSecure）。状態を変えるフォーム／API はCSRFを確認し、
ログアウトでセッションを無効化します。権限はサーバー側のセッションから決め、保存データは所有者で絞ります。
権限違いは403、他の住民の保存データは404、未認証API は401です。説明の経路も役割とCSRFをサーバー側で確認してからR8へ証拠を渡します。
現在の説明クライアントには操作ツールやその実行処理がないため、UI/APIの権限テストをAIツールの権限テストとは呼びません。
架空データを使うlocalhost の授業用実演であり、外部公開サービスではありません。

## 地図と出典

オフラインSVG はGTFS の座標と実際のshape を使い、shape がなければ停留所を結ぶ模式線と明記します。
欠損座標は省略し、0にはしません。同名停留所は代表する標柱であり、自宅や徒歩経路ではありません。
印は基準の外出判定であり、住民数や需要ではありません。路線形状は複数の運行日の背景情報です。
安中市あんバス4路線（CC BY 4.0）、11/19 取得、ID `9977c46c8d03`、有効期間2026-05-15〜2027-03-31。
完全なハッシュ・PDF照合・版表記の違いは照合記録にあります。安中駅〜市役所線・碓氷線・アンナカを含まず、
道路背景地図はダウンロードしません。

## 検証

入力、出典、欠損座標、基準の不変性、地図、セッション失効・偽造・CSRF・役割・所有者制限と、
確認→計算→保存→担当者の通しのテストを用意します。実データの5件は[参照の単位](midpoint-reference-checks.md)の
記録つきの外出です。未見評価とは呼びません。実行手順はREADMEを参照してください。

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
| D — 担当者の比較 | `planner` としてログインし、基準を確認してください。**11:35の北シャトル（KS）便を削除**、**平日18:05のKS便を土曜に追加**を別々に比較し、改善・悪化する外出と判定できない外出を説明してください。何を固定して比較したかも説明してください。可能なら比較の説明を要求してください。基準と両シナリオの根拠をダウンロードし、ファイルを開いて内容を確かめてください。 |
| E — 架空の集計 | `/planner/groups` を開き、**地区**、次に**地区＋時間帯＋目的**で集計してください。数値の意味、表示の違い、住民の外出を保存したことで件数が変わったかを説明してください。地区別の説明は**基準**に戻り、**Include grouped fictional checks**で**area**を選んで、不成立の判定が最も多い地区を質問してください。両方の集計表示の根拠をダウンロードして開いてください。 |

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
