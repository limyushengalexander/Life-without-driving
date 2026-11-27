# Unit: midpoint workspaces, access and baseline

Current contract: midpoint workflow plus the D-42/D-43 input extensions and D-50 screen integration proposal. Related requirements: R2–R5 and R7; accounts cross both workspaces.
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
saved record returns 404. Anonymous API calls return 401. AI tool permissions belong to the R8 unit.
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

## Decision log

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

現行の契約：中間の流れにD-42/D-43の入力とD-50の画面接続案を加えます。R2〜R5・R7 と両画面の権限に対応します。出典と外出の照合は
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
権限違いは403、他の住民の保存データは404、未認証API は401です。AIツールの権限は R8 の単位で扱います。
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

## 経緯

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
この接続方法はD-50に共同確認用の案として記録し、AIが人の承認を代行しません。検証結果はREADMEにだけ記載します。
