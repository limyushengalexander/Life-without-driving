# Life Without Driving

A local web prototype that checks whether someone without a car can make an outing and return the same day:
outward journey, time at the destination, and return journey. The first study area is Annaka, Japan.
**Code calculates. AI explains calculated results on request. A result means “works by the published timetable,” not a guarantee.**

English first; Japanese below. The class final is December 3. The current implementation and the final target
are separate: see the [build brief](docs/build-brief.md) and [plan](docs/plan.md).

**Midpoint recording (November 19):** [Watch or download the video](<1.125 Midpoint Video.mp4>)
(MP4, 4:21, approximately 65 MiB). The [risks slide](<Midpoint risks and limitations.pptx>) and
[recording script](docs/midpoint-video.md) are also included.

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
| Reference outing set and baseline | 16 cases, all matching the engine: hc-001 to hc-005 and tc-001 to tc-004 checked by a person in every row (hc-003–005 and tc-002–004 by Taka, Nov 25); tc-005–011 spot-checked by Taka after Claude Code compared every row (Nov 25); 5 held-out cases in `heldout/` (AI-prepared from the sources, checked by Taka at the Nov 27 meeting) matched the engine on the first run (Nov 27, `heldout/first-run-20261127-1527.json`; D-21); the stored demo baseline still has the 5 midpoint cases | Both |
| Resident and planner workspaces, result card | Resident transfer/appointment/budget controls and detailed results connected; planner scenario/grouping/explanation pages and versioned JSON evidence downloads implemented Nov 26; Alex’s Nov 27 screenshots verify resident AI, planner scenario AI, baseline-plus-groups AI and grouped suppression; full recording rehearsal and browser download checks remain pending | Alex |
| Accounts and permissions | Done (fictional, local) | Alex |
| Scenario comparison (R6) | Engine and command done with 2 scenarios (Nov 24; `scripts/compare_scenario.py`); Alex agreed Nov 26 (D-44); screen compares fixed inputs against the stored baseline, with four labels and evidence export | Engine Taka; screens Alex |
| Explanation and evaluation (R8) | Resident explanation and follow-up questions done via MIT Parley, with code checks and the fixed-sentence fallback (Nov 24; `scripts/explain_outing.py`); planner explanation of a scenario comparison (P1) done (Nov 25; `compare_scenario.py --explain`); planner questions on the baseline (P2) done (Nov 25; `scripts/ask_planner.py`); evaluation harness with 20 draft prompts (Nov 25; `scripts/run_r8_eval.py`); graded run `evals/results/r8-20261125-1128.json`: 19 correct, 1 missing, 0 invented, 0 wrong (Claude Code drafted, Taka confirmed; Nov 25), Taka's view: too many answers say "not known"; usefulness to be judged on the finished screens; Alex agreed Nov 26 (D-45–D-47, D-49; D-47 still needs recorded Taka approval); resident/P1/P2 screens connected, including optional grouped evidence for P2; Nov 27: optional AI package installed (`anthropic` 2.14.0), 32 targeted AI/workspace tests passed; own key saved in ignored `.env`; live resident explanation for development case `tc-001` returned source `ai` and passed evidence checks, including transfer/backup/fare details; local server started with these settings and `/login` returned HTTP 200; Alex’s Nov 27 screenshot confirms a live resident AI explanation in the browser for an over-budget outing (¥400 budget, ¥600 cash or ¥500 pass); Alex’s next screenshot confirms live planner scenario explanation (P1): 1 worsened (hc-001), 0 improved, 3 unchanged, 1 unresolved, matching a read-only recomputation; explicit scenario changes are not yet included in the AI comparison payload, causing avoidable uncertainty about the removed trip; Alex’s Nov 27 screenshot also verifies baseline-plus-groups AI (P2), identifying Matsuida’s 22 of 31 separately from the two unsuccessful reference outings (hc-002 and hc-004); all three live AI paths observed in-browser, while full visual rehearsal and broader accuracy/usefulness review remain pending, fixed fallback verified | Explanation Taka; screens Alex |
| Grouped fictional resident checks (R9) | Counting done (Nov 25; `scripts/group_checks.py`): 120 generated fictional checks, grouped by area, time band or purpose, groups under 5 hidden; Alex agreed Nov 26 (D-48); screen and export connected, with fixed k=5 and suppressed groups excluded; Alex’s Nov 27 browser screenshots verify area grouping (120 shown, 0 hidden groups) and all three dimensions (0 shown, 66 hidden groups); private resident saves remain separate | Counting Taka; screen Alex |
| ODPT public version | Not started | To assign |
| Report and change search (ODPT) | Not started (open: D-31–D-34) | To assign |

## Review the integrated screens (Nov 26)

Restart the local server after code changes. Keep the existing accounts; do not rerun account setup.
Resident: `/resident` → review → calculate → optional explanation/question or private save.
Planner: `/planner` for the saved baseline, `/planner/scenarios` for the two agreed changes, and
`/planner/groups` for the generated fictional checks. Each planner page offers a JSON evidence download.
AI runs only when **Explain / ask** is submitted. `serve.py` reads the same optional `LWD_AI_*` settings as the
CLI; without the optional dependency or settings, deterministic results and fixed explanations still work.
Questions are about the displayed evidence; conversation history is not persisted.

The main local store still holds the five-case midpoint baseline. To deliberately prepare a new snapshot of the
16 development outings (old snapshots are retained), run:

```powershell
.\.venv\Scripts\python.exe scripts/prepare_demo.py --db data/lwd.sqlite --store data/app.sqlite
```

Do **not** point preparation or check commands at `heldout/` before the agreed first evaluation. Review
`heldout/ax-001.json` through `ax-005.json` against their official PDF sources first; they are AI-prepared,
not yet human-confirmed. The walking cases test supplied minutes; the accepted class scope has no walking-limit
setting. UI wiring/export choices are recorded for joint review as D-50. Professor access is deferred at Alex’s request.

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
role and ownership boundaries, not just hidden navigation links. AI-tool permission tests and scenario-change
permissions remain final work because those features do not yet exist. Do not use real personal data.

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
| 参照の外出セットと基準 | 16件、すべてエンジンと一致：hc-001〜005 と tc-001〜004 は人が全行を確認（hc-003〜005 と tc-002〜004 は Taka、11/25）。tc-005〜011 は Claude Code が全行を照らしたうえで Taka が抜き取りで確認（11/25）。`heldout/` の未見の5件（AI が出典から用意し、11/27 の定例で Taka が確認）は、初回の実行でエンジンと一致（11/27、`heldout/first-run-20261127-1527.json`。D-21）。デモの保存した基準は中間発表の5件のまま | ふたり |
| 住民と担当者の画面、結果カード | 住民の乗り換え・予約・予算入力と詳細結果、担当者の比較・集計・説明画面、版つきJSON出力を接続（11/26）。Alexの11/27の画像で住民AI・担当者の比較AI・基準＋集計AI・少数群の非表示を確認。録画全体のリハーサルとブラウザーでの出力確認はこれから | Alex |
| アカウントと権限 | 完了（架空、手元） | Alex |
| シナリオ比較（R6） | エンジンとコマンドは2つのシナリオで完了（11/24、`scripts/compare_scenario.py`）。Alexが11/26に合意（D-44）。画面は保存した基準と固定入力で4分類を比較し、根拠を出力 | エンジン Taka、画面 Alex |
| 説明と評価（R8） | 住民向けの説明と続けての質問は、MIT Parley 経由で、コードの確認と決まった文への切り替えつきで完了（11/24、`scripts/explain_outing.py`）。担当者向けのシナリオ比較の説明（P1）も完了（11/25、`compare_scenario.py --explain`）。基準への担当者の質問（P2）も完了（11/25、`scripts/ask_planner.py`）。評価の仕組みと下書きの20問（11/25、`scripts/run_r8_eval.py`）。採点した実行 `evals/results/r8-20261125-1128.json`：correct 19、missing 1、invented 0、wrong 0（Claude Code が下書き、Taka が確認。11/25）。Taka の見方：「分からない」が多すぎる。有効さは完成した画面で判断する。Alexが11/26に合意（D-45〜D-47、D-49。D-47はTakaの正式承認が未記録）。住民・P1・P2の画面を接続。11/27：追加パッケージ（`anthropic` 2.14.0）を導入し、関連テスト32件が通過。自分のキーをGit対象外の`.env`へ保存。開発用`tc-001`の実接続は`ai`を返し、乗り換え・代替便・運賃の根拠確認を通過。設定を読み込んだローカルサーバーを起動し、`/login`がHTTP 200を返すことを確認。Alexの11/27の画像で、予算超過（予算400円、現金600円または1日券500円）の住民AI説明をブラウザー上で確認。続く画像で担当者のシナリオ説明（P1）を確認：悪化1件（hc-001）・改善0件・不変3件・未解決1件で、読取り専用の再計算と一致。AIへの比較データに変更の定義がなく、削除便への不確実さが残る。続く11/27の画像で基準＋集計への質問（P2）も確認：松井田31件中22件と、参照外出の不成立2件（hc-002・hc-004）を区別。3つの実AI経路をブラウザーで確認したが、全体のリハーサルと幅広い正確さ・有効さの評価はこれから。定型文への切り替えは確認済み | 説明 Taka、画面 Alex |
| 架空の住民の判定のまとめ（R9） | 数える部分は完了（11/25、`scripts/group_checks.py`）：作った架空の判定 120件を、地域・時間帯・用事でまとめ、5件未満は隠す。Alexが11/26に合意（D-48）。画面と出力を接続。Alexの11/27のブラウザー画像で、地域別は120件表示・非表示0群、3軸の組合せは0件表示・非表示66群を確認。k=5で少数群を隠し、私的な住民履歴は混ぜない | 数える部分 Taka、画面 Alex |
| ODPT の公開版 | 未着手 | 未定 |
| 知らせる機能と変更の探索（ODPT） | 未着手（未決：D-31〜D-34） | 未定 |

画面の確認：コード変更後にサーバーを再起動します。既存のアカウント設定はやり直しません。
住民は`/resident`、担当者は`/planner`・`/planner/scenarios`・`/planner/groups`を使います。
説明ボタンだけがAIを呼び、設定や追加パッケージがない場合は定型文が出ます。履歴を保存するチャットではありません。
現在の通常ストアの基準は中間の5件です。16件の開発用外出へ更新するときだけ上の`prepare_demo.py`を実行します。
`heldout/`を準備コマンドやエンジンに渡す前に、5件の期待値をPDFと人が照合してください。
D-50は画面と出力方法の共同確認用の案です。教授の招待はAlexの指示で後回しにします。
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
他人の記録を取得できないことを UI/API のテストで調べます。AI ツールやシナリオ変更はまだないため、その権限テストは今後です。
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
