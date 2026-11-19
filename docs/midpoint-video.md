# Midpoint video (Nov 19): recording plan

Recorded deliverable: [midpoint video](<../1.125 Midpoint Video.mp4>) (MP4, **4:21**).
The [risks slide](<../Midpoint risks and limitations.pptx>) is included alongside it. The timings below remain
the rehearsal/editing guide rather than measured timestamps from the finished recording.

Updated November 19 for the local midpoint implementation. Alex records and submits the video. Keep the
professor's seven sections. The requirement is **approximately 4 minutes, maximum 5 minutes**; this outline
uses a **4-minute-50-second editing guide**, with 10 seconds below the maximum. Your timed read of the
earlier 448-word narration was **3:10**. The current script has **618 words**, including the agreed delivery-risk
paragraph, giving approximately **4:22 of narration at the same pace**, with about 28 seconds in the guide
for screen actions and transitions. English narration and
the `--romaji` display are used for the class audience. Introduce the project without naming a collaborator
unless their inclusion has been agreed. The December 3 full-proposal target remains in [plan.md](plan.md).

## Suggested sequence (about 4:22 narration; 4:50 editing guide)

| Part | Editing guide | Suggested narration | What is on screen |
|---|---|---|---|
| Introduction | 0:00–0:30 | “Life Without Driving connects our 1.125 class project with the Japan ODPT Challenge 2026, a competition to build services using public transport open data to address local mobility problems. The class deliverable builds and tests the core journey engine and resident and planner workspaces. After the December final, we plan to extend that foundation into the ODPT deliverable. Our first study area is Annaka, Japan.” | Project title and Annaka; 1.125 class prototype → December class deliverable → extended ODPT submission. |
| Pitch | 0:30–1:10 | “For someone who no longer drives, reaching the shops is only part of the problem: they need time there and a bus home. Our proposal review found that Google Maps plans routes, Komibasu supports bus-route design, and Traffic Echo maps service gaps; complete activity-and-return checks remained unverified for several tools. Life Without Driving checks the whole outing and explains why it fails. Our planned planner comparison will show which modelled outings a timetable change helps or harms, without claiming to measure actual demand.” | Adapt proposal.pdf, slide 2 of 7: existing tools cover parts of the task; retain “unverified” for complete outing checks. Then show outward → activity → return. |
| Technology | 1:10–1:40 | “HTML and CSS provide the interface; Python handles requests and permissions; SQLite stores timetables and versioned baseline results. The journey engine checks the outward trip, activity, and return. This applies our lessons on web architecture, databases, and access control. We use Codex and Claude Code for development and pytest for testing. RAG-based AI explanations are planned; today, the app uses Python-generated explanations, with no language model running.” | Two-row flow: user actions above, matching Python/data operations below; imported GTFS and prepared baseline at the side. Blue lesson references: web/architecture (3–4), permissions (7), SQLite (8), testing (12). RAG (9–10) is labelled planned. See the lesson links below. |
| Code | 1:40–2:30 | “The data layer loads services for the date. The engine checks the outward bus, supplied walking minutes, the activity, and the return deadline. Missing data remains unknown. Roles and record ownership are checked on the server. Our five reference cases have expected results recorded from source material: two were checked by people, and three still need human confirmation. **Our software tests check missing timetable information, impossible returns, invalid inputs, and attempts to open another account’s saved outing. We also distinguish a timetable failure from an unknown result: a date outside the timetable’s valid period stays unknown, rather than being presented as proof that no service exists. This matters when interpreting the map.**” | Follow the five code shots below: dated timetable → outing calculation → server permissions → actual pytest summary → unknown-date check. Keep automated-test and reference-outing counts separate. |
| Demo | 2:30–3:40 | “I sign in as a fictional resident, review my request and confirm it. With five minutes of walking at each end, this shop gets me home at 12:33, before 13:00. The card shows why, along with assumptions and data dates. I can save it privately. This account cannot open the planner workspace. Signing in as the planner shows the stored baseline map and table: a successful outing, a failed return, and a date we cannot determine. **The planner is viewing five predefined test outings, calculated by the same engine as the resident form. These are checks, not a count of residents or actual demand. Each baseline has a version and a link to its timetable source. Saving my resident outing does not change it, so later comparisons can start from an unchanged reference.**” | Follow the six demo shots below. Use cuts between accounts; never show a password or credentials file. |
| Risks | 3:40–4:15 | “This midpoint version checks direct buses and one destination. Walking is supplied, not calculated. The selected feed omits two local lines, and results depend on its validity dates. When an outing fails, only the first reason is shown, so another problem can be hidden. These results describe a timetable, not a guarantee.”<br><br>**“Looking ahead to December 3, the main delivery risk is integrating the remaining features while leaving enough time for independent journey checks, permission testing and user feedback.”** | Midpoint limitations: selected coverage; direct buses; given walking; first reason only; date-bound results. Then point to a separate December 3 delivery-risk note: integration plus time for independent checks, permission tests and user feedback. |
| Next steps | 4:15–4:50 | “By December 3, our target is the full agreed class proposal: walking and transfer constraints, fares, timetable comparisons, grounded AI explanations, and grouped fictional resident checks. We will expand human-checked and held-out cases, evaluate access and AI behavior, run proxy user tests, and deliver a repeatable final demo. **For each future timetable scenario, we will keep the outing conditions fixed and compare both improvements and losses. Helping one trip may make another worse, so both sides must be visible.**” | December 3 checklist from the plan, labelled **target**, with R6/R8/R9 and remaining validation clearly unfinished. |

**Bold sentences are the new narration.** Read them as part of their sections. These time slots are editing
guides; check the complete recording, including screen actions, against the five-minute limit.

The agreed Risks section is **79 words**, about **34 seconds** at your measured pace. Its 35-second slot
allows only a short pause between the midpoint limitations and the December 3 delivery risk; rehearse it aloud.

The Introduction and Pitch draw on `proposal.pdf`, slide 2 of 7, and the class-to-ODPT path in
[plan.md](plan.md). The tool comparison reflects the proposal review: “unverified” does not mean a capability
is absent. Rehearse the full video and keep the final export under **5:00**, including titles and transitions.

## Technology: lesson links and screen notes

The spoken version is 67 words, intended for about 30 seconds. The detailed references belong on the slide or
in speaker notes. These are local course files in the `1.125` lesson folders, not files distributed with the repo.

| Topic | Course reference | Connection to this app |
|---|---|---|
| Data-driven web interface | [Lesson 3 — Information Web Site](<../../../Lesson 3/Lesson 03 — Information Web Site.docx>), “Site requirements” | Form/workspaces, maps and tables, filters, sources and limitations. |
| Front end, server and storage | [Lesson 4 transcript](<../../../Lesson 4/Lesson 4.vtt>), 00:21:12–00:22:26 | HTML/CSS interface → Python request handling → SQLite; separate the visible action from its processing. |
| Data layer and permissions | [Lesson 7 — Build a DataCenter Challenge](<../../../Lesson 7/Lesson 07 — Build a DataCenter Challenge.docx>), Steps 10 and 17 | Storage functions behind the server; authenticated identity and role checks on protected endpoints. |
| SQLite and Python | [Lesson 8 — SQLite](<../../../Lesson 8/databases IV - SQLite.pptx>), slides 2–5; [Python + DB](<../../../Lesson 8/databases VII - Python + DB.pptx>), slides 4–5 | Import GTFS into SQLite and read it through Python; retain data provenance and computed baseline versions. |
| Retrieval and grounded answers — planned | [Lesson 10 — RAG Retrieval Flows](<../../../Lesson 10/RAG_Retrieval_Flows_Final.pptx>), slides 9 and 11 | Future explanations should be checked against retrieved citations, state insufficient evidence, and be evaluated with repeatable questions. This is not running in the midpoint app. |
| Testing and evaluation | [Lesson 12 — evals](<../../../Lesson 12/evals.pptx>), slide 14 | Regression, integration and end-to-end checks; the app uses pytest for engine, storage and access behavior. |

For the two-row flow diagram:

- **Before use:** import GTFS schedules, service calendars and exceptions into SQLite; explicitly calculate and
  store the planner baseline from predefined reference outings.
- **Top row:** resident confirms an outing → reads its result → optionally saves or revises it; planner inspects
  the separately prepared baseline.
- **Bottom row:** Python web server checks inputs and permissions → journey engine calculates → result and source
  metadata are displayed; the planner reads a stored snapshot. A resident save does not update the baseline.
- **Blue lesson links:** connect these implemented steps to Lessons 3–4, 7, 8 and 12. Show the future RAG link to
  Lessons 9–10 with a clear **planned** label.

Current implementation: Python standard-library WSGI (`wsgiref`), HTML/CSS, SQLite and an offline SVG map.
FastAPI appears in course/proposal material but is not the current server. Timetable scenario copies,
RAG retrieval, AI citations and AI-failure fallback are final-target work; do not narrate them as implemented.
Codex and Claude Code are development tools. No runtime LLM or model choice is implemented in the app yet.
Source/result versioning is implemented; the remaining scenario comparison will build on that foundation.

## Code: what to show in VS Code (50 seconds)

Open the `Project` folder in VS Code. Before recording, use **Ctrl+P** to open each file below and **Ctrl+G**
to jump to its line number. Prepare the tabs, enlarge the text until it is readable in the recording, and
select only the few relevant lines. These line numbers refer to the current November 19 working copy;
search for the named function or expression if later edits move them. Keep the existing narration and use
these shots as its visual evidence; there is no need to read the Python syntax aloud.

| Video time | File and lines | Point to this |
|---|---|---|
| 1:40–1:48 | [src/lwd/data/timetable.py](../src/lwd/data/timetable.py), `load_day`, lines 63–86 | Feed validity is checked; `active_service_ids(conn, feed_id, day)` at line 84 selects the services for the requested day. |
| 1:48–2:00 | [src/lwd/engine/journey.py](../src/lwd/engine/journey.py), inside `check_outing`, lines 110–135 | The `# Outward`, `# Activity` and `# Return` blocks at 110, 123 and 128. Walking minutes affect departure, activity and the home-by deadline. |
| 2:00–2:10 | [src/lwd/web/app.py](../src/lwd/web/app.py), lines 326–331; then [src/lwd/data/access.py](../src/lwd/data/access.py), lines 232–236 | The server requires a session and the correct role, returning `403 Forbidden` for a role mismatch. The saved-record query uses both `id` and `user_id`, so knowing a record ID alone does not grant access. |
| 2:10–2:20 | PowerShell: completed pytest command and its final summary | Show the actual result from the rehearsal. Caption the automated-test count separately from **5 reference outings: 2 human checked; 3 source checked, human confirmation pending**. |
| 2:20–2:30 | [src/lwd/engine/journey.py](../src/lwd/engine/journey.py), lines 101–103 | `if not day.in_valid_dates` returns `unable_to_determine` with `date_outside_timetable`. This is the concrete example behind the final sentence about unknown results. |

For the test shot, open a **new terminal** and run this from `Project`, leaving the app server's terminal running:

```powershell
.\.venv\Scripts\python.exe -m pytest -q
```

Let the command finish before recording the shot; show the command and genuine final summary rather than
spending video time waiting. The last verified full run had **145 passed**, but use whatever the new run
actually reports. If it fails, resolve or report the failure before claiming a passing run. Automated tests
check software behavior; they are not 145 independently human-checked outings. The reference set has five
outings, with the review status above. Keep credentials files closed throughout recording.

If Windows reports setup errors involving permissions on pytest's temporary folder, use the
[README temporary-folder commands](../README.md#windows-pytest-temporary-folder-permissions), then record
the result of that run. A passing run in the coding sandbox does not confirm your own terminal's run.

Alex's screenshot shared on November 19 confirms **145 passed in 58.24s** in the normal terminal using the
isolated temporary folder and disabled result cache. That completed run is suitable for the test-result shot.

## Prepare before recording

Use the [README setup](../README.md) from the repository root. On the prepared environment:

```powershell
.\.venv\Scripts\python.exe scripts/prepare_demo.py --db data/lwd.sqlite --store data/app.sqlite
.\.venv\Scripts\python.exe scripts/serve.py --romaji --store data/app.sqlite
```

Run account setup only once; it refuses to replace existing accounts. Read `secrets/demo-accounts.txt` privately
before recording and close it. It is ignored by Git and is never a video asset. Start at **http://localhost:8000/**.
All travel dates and times below are Japan local time; Boston time is used for the project logs only.

The demonstration uses the audited November 19 feed in `data/lwd.sqlite`. Its provenance and SHA256 are in the
[reference audit](units/midpoint-reference-checks.md). For repeatability, retain its ZIP and manifest and use
`fetch_gtfs.py --from-disk` before preparing the baseline. A fresh online download is not guaranteed to be the
same version. Show actual test results from the final rehearsal; do not narrate an old test total.

## Six demo shots (70-second editing guide)

1. **2:30–2:40 — Resident sign-in and form.** Sign in as `resident-a`, with the password entry hidden from the
   recording. Select Minorigaoka 3-bangai (`みのりが丘３番街`) → Beisia Mall entrance (`ベイシアモール入口`),
   **November 17, 2026**, leave after **09:00**, home by **13:00**, activity **60 minutes**, home walk **5 minutes**,
   destination walk **5 minutes**. This is the human-checked walking variant of hc-001.
2. **2:40–2:50 — Review and confirmation.** Show the request summary, including the two walking inputs and Japan
   local time, then confirm the calculation. The summary is a confirmation step, not an invented journey result.
3. **2:50–3:05 — Result and evidence.** Show leave-home **09:13**, bus **09:18 → 09:47**, activity **09:52–10:52**,
   return **12:07 → 12:28**, home **12:33**. Point to `works_by_timetable`, source/retrieval/validity dates and
   walking assumptions. Save the fictional result and open the resident's own saved list.
4. **3:05–3:15 — Role boundary.** While still a resident, request `/planner` directly and show the denial. A hidden
   menu alone is not the proof. The current tests additionally check API access and other residents' saved-record
   ownership; do not claim this one shot demonstrates every permission boundary.
5. **3:15–3:25 — Planner sign-in and baseline.** Log out, cut away from password entry, then sign in as `planner`.
   Open the stored baseline map/table. Explain that it comes from the five reference files and the imported feed,
   not from residents' private saved records. Show the baseline version and preparation/source information.
6. **3:25–3:40 — Different outcomes.** Show hc-002's Saturday failed return and hc-005's out-of-coverage date,
   alongside a successful case. The unknown result means the feed does not cover the date. The map is published
   route geometry and stop positions, not a walking route or evidence of actual demand.

If typing or signing in takes longer, use cuts between these real steps. Keep the entered values and displayed
results visible; do not replace working steps with mock screens. A short CLI check is a backup demonstration,
not the primary flow:

```powershell
.\.venv\Scripts\python.exe scripts/check_outing.py outings/hc-001.json --romaji
.\.venv\Scripts\python.exe scripts/check_outing.py outings/hc-002.json --romaji
```

The saved hc-001 file uses **zero walking**, so its CLI result is home **12:28**, unlike the five-minute walking
form example above. State the inputs if using that backup.

## Claims to keep precise

- **Scope of Risks:** “This midpoint version” means the current midpoint implementation. Direct buses and supplied,
  unchecked walking are midpoint limits; one destination per outing remains deliberate class scope.
  First-failure-only reporting has no committed final fix. Coverage, validity dates and the distinction
  between timetable feasibility and actual travel remain relevant beyond the midpoint. The second paragraph
  now addresses the main December 3 delivery risk: integrating the remaining features while leaving time
  for independent journey checks, permission testing and user feedback. Both paragraphs are included in
  the narration and timing totals above.
- Five documented references; **two human checked, three source checked by Codex with human confirmation pending**.
  No held-out validation claim yet. Software tests are a different count.
- Login/role checks, private fictional saving and a baseline map are midpoint functionality. Public deployment,
  AI-tool authorization and scenario-change permissions are not demonstrated by these local flows.
- Python templates explain current results. AI explanations, fares, transfers, scenario comparisons and R9
  aggregated fictional submissions remain December 3 work. The planner's baseline table is not R9.
- Preserve “only the first failing reason” in Risks, as decided November 18 at 22:06.
- The map uses Annaka City GTFS (CC BY 4.0); retain attribution. Solid lines are published GTFS shapes. If a usable
  shape is missing, dashed lines are explicitly labelled schematic stop connections, not road geometry. Missing
  coordinates break the line, and unplaced cases remain in the table.

## Decision log

### 2026-11-19 07:25:19.562 — Adopt the two-part Risks narration

- **Question:** Alex supplied the final wording for midpoint limitations followed by the December 3 delivery risk.
- **Considered:** the first paragraph adds “midpoint”; the second adds 27 words, increasing Risks from 51 to 79 words and the full script from 590 to 618. The measured reading pace gives about 34 seconds for Risks and 4:22 for the full narration.
- **Decided:** use both English paragraphs exactly as supplied, with a matching Japanese version. Allocate 3:40–4:15 to Risks and 4:15–4:50 to Next steps, leaving 10 seconds below the maximum.
- **Body changes:** replaced the Risks narration, updated screen notes and scope guidance, and revised current word counts and timing estimates. Earlier sections and application code are unchanged.

### 2026-11-19 07:22:55.321 — Clarify the quoted Risks paragraph and accept the test shot

- **Question:** Alex supplied the existing Risks narration and a screenshot of the successful normal-terminal test run.
- **Considered:** current implementation limits, deliberate class scope, ongoing data boundaries and the broader delivery risk; the screenshot reports 145 passed in 58.24s.
- **Decided:** retain the existing narration and timing, clarify what “This version” means, and provide an optional forward-looking bridge outside the timed script. Accept the supplied run as the actual test-shot evidence.
- **Body changes:** added scope guidance and the confirmed normal-terminal test result; no application code changed.

### 2026-11-19 06:35:19.067 — Make the Code segment directly recordable

- **Question:** which code should be shown, and how should the function, permission and test-result shots be recorded?
- **Considered:** the existing 50-second Code slot, the current function locations, readable excerpts, and the difference between automated tests and reviewed reference outings.
- **Decided:** use five shots with exact files and line numbers, show role and record-owner enforcement, run pytest in a separate terminal, and finish on the out-of-validity unknown-result branch.
- **Body changes:** added bilingual VS Code navigation, shot timing and test-recording instructions; retained the narration and total video timing. No application code changed.

### 2026-11-19 05:53:51.906 — Add one minute using Alex’s measured reading pace

- **Question:** the script takes 3:10 in Alex’s test; add about one more minute of narration.
- **Considered:** the existing 448 spoken words imply about 141.5 words/minute; adding time to the old estimated slots would not reflect that measurement.
- **Decided:** add 142 words across Code (tests and unknown results), Demo (baseline meaning and provenance) and Next steps (scenario gains and losses). Estimated narration is 4:10 at the same pace; the actual recording must be rehearsed.
- **Body changes:** integrated and highlighted the additions in both languages, distinguished narration duration from the 4:40 editing guide, and rebalanced Code/Demo/Risks/Next steps plus the six demo shots. No app functionality changed.

### 2026-11-19 05:41:27.762 — Ground the Technology section in lessons and the current build

- **Question:** revise the 30-second Technology narration using the lesson folders and the supplied architecture description.
- **Considered:** Lessons 3–4 (web and architecture), 7 (data layer and server permissions), 8 (SQLite/Python), 9–10 (RAG) and 12 (evaluation); current runtime uses WSGI and has no RAG, LLM or timetable scenarios.
- **Decided:** use a 67-word description of implemented technologies, development tools and tests; identify RAG/AI as planned. Keep detailed flow and lesson links in screen notes.
- **Body changes:** rewrote Technology in both languages, added traceable course references and diagram-label guidance, allocated 30 seconds, and shifted subsequent shots to a 4:40 total. No application code changed.

### 2026-11-19 04:55:58.226 — Explain the ODPT path and the existing-tool gap

- **Question:** add the ODPT Challenge context and class-to-ODPT progression, and use proposal slide 2 to sharpen the Pitch.
- **Considered:** the slide's tool comparison distinguishes documented capabilities from unverified whole-outing checks; the user allows approximately four minutes, up to five.
- **Decided:** expand Introduction to 30 seconds and Pitch to 40 seconds, preserve the later narration and 75-second demo, and target 4:35 overall.
- **Body changes:** revised both language versions and shifted all section/demo timestamps; retained “unverified” and labelled timetable-change comparison as planned.

### 2026-11-19 — Demonstrate the implemented local midpoint flow

- **Question:** update the November 17 terminal-only outline for the resident/planner implementation and current
  December 3 commitment.
- **Considered:** retain the seven presentation sections; give the real interaction more screen time; separate
  the independently reviewed source cases from confirmed human checks and the finished features from targets.
- **Decided:** use the four-minute sequence above, with account boundaries, review/confirmation, result
  provenance, private saving and the stored baseline map/table. Keep the first-reason-only limitation.
- **Body changes:** narration, recording steps, setup instructions, current limitations and final targets.

---

# 中間の動画（11/19）：録画の計画

録画済みの成果物：[中間の動画](<../1.125 Midpoint Video.mp4>)（MP4、**4分21秒**）。
[リスクのスライド](<../Midpoint risks and limitations.pptx>)も含みます。下の時間は練習・編集の目安であり、
完成動画の実測タイムスタンプではありません。

11月19日のローカル実装に合わせて更新しました。録画と提出は Alex です。先生の7つの部分を保ち、
**約4分、最大5分**という条件に合わせ、**編集の目安を4分50秒**とし、上限まで10秒を残します。
以前の448語の読み上げは実測**3分10秒**でした。合意した完成リスクの段落を含む現在の英語は**618語**で、
同じ速さなら**読み上げ約4分22秒**となり、編集の目安には操作・切り替え用の約28秒が含まれます。授業向けに英語の説明と `--romaji` 表示を使います。共同作業者を名前で紹介する場合は、
その掲載が合意済みか確認します。12月3日の提案全体を仕上げる目標は[計画](plan.md)に残ります。

## 構成案（読み上げ約4:22、編集の目安4:50）

| 部分 | 編集の目安 | 話す内容 | 画面 |
|---|---|---|---|
| Introduction | 0:00〜0:30 | Life Without Drivingは、1.125の授業プロジェクトからJapan ODPT Challenge 2026につながる取り組みです。公共交通のオープンデータを使い、地域の移動課題を解決するサービスを作るコンペティションです。授業の成果物では、核となる判定エンジンと住民・担当者の画面を作り検証します。12月の最終提出後、その基盤をODPTの成果物へ拡張する計画です。最初の地域は安中市です。 | タイトルと安中市。1.125の試作→12月の授業成果物→拡張したODPT応募。 |
| Pitch | 0:30〜1:10 | 運転をやめた人には、店へ行けるだけでなく、用事の時間と帰りのバスが必要です。提案時の調査では、Google Mapsは経路、Komibasuはバス路線設計、Traffic Echoはサービスの空白を扱いますが、用事と帰りを含む通しの判定は複数のツールで未確認でした。Life Without Drivingは外出全体を判定し、成り立たない理由を示します。今後の担当者向け比較では、時刻表変更がどのモデル上の外出を改善・悪化させるかを示し、実際の需要を測ったとは主張しません。 | proposal.pdfの2/7枚目を使い、既存ツールが扱う部分と、通しの判定の「未確認」を残す。行き→用事→帰りへつなぐ。 |
| Technology | 1:10〜1:40 | 画面はHTMLとCSS、リクエスト処理と権限確認はPython、時刻表と版管理した基準結果の保存はSQLiteです。判定エンジンが行き・用事・帰りを確認します。授業のWeb構成・データベース・アクセス制御を応用しています。開発にはCodexとClaude Code、テストにはpytestを使います。RAGによるAI説明は今後の計画で、現在の説明はPythonが生成し、アプリ内で言語モデルは動いていません。 | 上段に利用者の操作、下段にPythonとデータの処理。横にGTFS取り込みと基準の準備。青い参照はWeb・構成（3〜4）、権限（7）、SQLite（8）、テスト（12）。RAG（9〜10）は今後と明示。下の教材対応表を参照。 |
| Code | 1:40〜2:30 | 運行日を読み、直通便・与えた徒歩・用事・帰宅期限を計算する。欠けた値は不明のまま。役割と記録の所有者はサーバーで確認する。参照5件のうち人の確認は2件、追加3件の人による確認は未了。 **ソフトウェアのテストでは、時刻表の欠損、成立しない帰り、無効な入力、別のアカウントの保存外出を開く試みを確認します。また、時刻表上の不成立と判定不能を分けます。有効期間外の日付は不明のままとし、運行が存在しない証拠として示しません。地図を解釈するときにも、この区別が大切です。** | 下の5カット：日付の読み込み→外出の計算→サーバー権限→実際のpytest結果→日付不明の判定。自動テストと参照外出の件数を分ける。 |
| Demo | 2:30〜3:40 | 架空の住民でサインインし、内容を確認して計算する。両端徒歩5分の買い物で12:33帰宅、13時に間に合う。根拠と日付を読み本人用に保存。住民では担当者画面に入れない。担当者でサインインすると保存した基準地図と表で成功・失敗・不明を見る。 **担当者が見ているのは、住民フォームと同じエンジンで計算した事前定義の外出5件です。これは判定の回数であり、住民数や実際の需要ではありません。各基準には版と時刻表の出典リンクがあります。住民として外出を保存してもこの基準は変わらず、今後の比較を同じ参照点から始められます。** | 下の6つの実演。パスワード入力は映さず、アカウント切替は編集でつなぐ。 |
| Risks | 3:40〜4:15 | この中間版は直通便と目的地1つを判定します。徒歩時間は入力された値で、アプリが算出するものではありません。選択したフィードには地元の2路線が含まれず、結果は有効期間に依存します。外出が成立しないときは最初の理由だけを示すため、別の問題が隠れることがあります。結果は時刻表上の判定であり、移動の保証ではありません。<br><br>**12月3日に向けた主な完成リスクは、残る機能を統合しながら、独立した外出の照合、権限テスト、利用者からの意見を得る時間を十分に確保することです。** | 中間の限界：対象範囲、直通便、与えた徒歩、最初の理由のみ、日付。次に別枠の12月3日の完成リスク：機能統合と独立した照合・権限テスト・利用者の意見を得る時間。 |
| Next steps | 4:15〜4:50 | 12月3日までに提案の授業版全体を目指す。徒歩・乗り換えの制約、運賃、時刻表の変更比較、根拠つきAI説明、架空の住民の集計。人が確認したケースと未見の評価、権限・AIの評価、代理ユーザーのテスト、再現できるデモを進める。 **今後の各シナリオでは、外出条件を固定して改善と悪化の両方を比較します。ある移動を助ける変更が別の移動を悪化させることもあるため、両方を見せる必要があります。** | **目標**と明示した最終の一覧。R6・R8・R9と未完了の検証。 |

**太字が追加したナレーションです。** 各部分の続きとして読みます。時刻は編集の目安なので、
実際の操作を含めた完成動画を5分以内に収めてください。

合意したRisksの英語は**79語**で、実測の読み上げ速度では**約34秒**です。35秒枠では中間の限界から
12月3日の完成リスクへの短い間だけが取れるので、声に出して所要時間を確認してください。

IntroductionとPitchは`proposal.pdf`の2/7枚目と、[計画](plan.md)の授業からODPTへの流れに基づきます。
比較は提案時点の調査であり、「未確認」は「機能がない」という意味ではありません。タイトルと切り替えを含めて
通し練習をし、書き出す動画を**5:00未満**に収めます。

## Technology：教材との対応と画面メモ

英語の読み上げは67語、約30秒です。詳しい教材参照はスライドや発表者ノートに置きます。
リンクは `1.125` のローカル教材であり、リポジトリに配布するファイルではありません。

| 内容 | 教材 | このアプリへの応用 |
|---|---|---|
| データを使うWeb画面 | [Lesson 3 — Information Web Site](<../../../Lesson 3/Lesson 03 — Information Web Site.docx>)、Site requirements | 画面、地図・表、絞り込み、出典、限界の表示。 |
| 画面・サーバー・保存 | [Lesson 4字幕](<../../../Lesson 4/Lesson 4.vtt>)、00:21:12〜00:22:26 | HTML/CSS→Pythonの処理→SQLite。利用者の操作と内部処理を対応づける。 |
| データ層と権限 | [Lesson 7 — Build a DataCenter Challenge](<../../../Lesson 7/Lesson 07 — Build a DataCenter Challenge.docx>)、Step 10・17 | 保存領域を関数で扱い、保護したAPIでも本人と役割をサーバー側で確認。 |
| SQLiteとPython | [Lesson 8 — SQLite](<../../../Lesson 8/databases IV - SQLite.pptx>)、2〜5枚目；[Python + DB](<../../../Lesson 8/databases VII - Python + DB.pptx>)、4〜5枚目 | GTFSの取り込み・Pythonからの参照・出典・基準結果の版管理。 |
| 検索と根拠つき回答（今後） | [Lesson 10 — RAG Retrieval Flows](<../../../Lesson 10/RAG_Retrieval_Flows_Final.pptx>)、9・11枚目 | 引用と回答を照合し、証拠不足を示して同じ質問で評価する。中間のアプリでは未実装。 |
| テストと評価 | [Lesson 12 — evals](<../../../Lesson 12/evals.pptx>)、14枚目 | 回帰・統合・通しのテスト。アプリはpytestでエンジン・保存・権限を確認。 |

2段の図では、使用前のGTFS時刻表・運行日・例外の取り込みと参照外出からの基準計算を横に置きます。
上段は住民の確認→結果→任意の保存／修正と、担当者による別の基準の閲覧。下段はPythonの入力・権限確認→
計算→結果と出典、担当者側は保存した基準の読み込みです。住民の保存で基準は変わりません。
青いリンクは実装部分をLesson 3〜4・7・8・12へ、将来のRAGをLesson 9〜10へ結び、後者には**今後**と表示します。

現状はPython標準ライブラリのWSGI（`wsgiref`）、HTML/CSS、SQLite、オフラインSVG地図です。
FastAPIは教材・提案には登場しますが現状のサーバーではありません。時刻表のコピーによるシナリオ、RAG、
AIの引用と失敗時の代替表示は最終の目標です。CodexとClaude Codeは開発用で、アプリ内のLLMやモデル選択は未実装。
出典と結果の版管理は実装済みで、今後のシナリオ比較の土台になります。

## Code：VS Codeで映す場所（50秒）

VS Codeで`Project`フォルダを開きます。録画前に**Ctrl+P**で各ファイルを開き、**Ctrl+G**で行番号へ移動します。
タブを準備して文字を読みやすい大きさにし、必要な数行だけを選択します。行番号は11月19日の現在の作業コピーに
対応します。編集でずれた場合は関数名や式で検索してください。既存のナレーションにこの画面を合わせ、Pythonの構文を
そのまま読み上げる必要はありません。

| 動画の時刻 | ファイルと行 | 指し示す内容 |
|---|---|---|
| 1:40〜1:48 | [src/lwd/data/timetable.py](../src/lwd/data/timetable.py)、`load_day`、63〜86行 | 有効期間の確認と、84行の`active_service_ids(conn, feed_id, day)`による指定日の運行選択。 |
| 1:48〜2:00 | [src/lwd/engine/journey.py](../src/lwd/engine/journey.py)、`check_outing`内、110〜135行 | 110行の`# Outward`、123行の`# Activity`、128行の`# Return`。徒歩時間が出発・用事・帰宅期限に反映される。 |
| 2:00〜2:10 | [src/lwd/web/app.py](../src/lwd/web/app.py)、326〜331行；続けて[src/lwd/data/access.py](../src/lwd/data/access.py)、232〜236行 | サーバーがセッションと役割を確認し、役割の不一致で`403 Forbidden`を返す。保存記録は`id`と`user_id`の両方で検索し、記録IDを知るだけでは開けない。 |
| 2:10〜2:20 | PowerShellのpytestコマンドと完了後の集計行 | 通し練習時の実際の結果を示す。自動テスト件数と、**参照外出5件：人の確認2件、出典確認済み・人の確認待ち3件**を別々に表示する。 |
| 2:20〜2:30 | [src/lwd/engine/journey.py](../src/lwd/engine/journey.py)、101〜103行 | `if not day.in_valid_dates`が`unable_to_determine`と`date_outside_timetable`を返す箇所。不明についての最後の説明を裏づける。 |

アプリのサーバーを動かしているターミナルはそのままにし、**新しいターミナル**を開いて`Project`から
`.\.venv\Scripts\python.exe -m pytest -q`を実行します。完了を待ってからコマンドと実際の集計行を録画し、
実行待ちの時間は動画に入れません。直近に確認した全体実行は**145 passed**でしたが、新しい実行が実際に示す結果を
使います。失敗した場合は解決するか失敗を伝えてから、成功と主張してください。自動テストはソフトウェアの挙動の確認であり、
145件の外出を人が独立に確認したという意味ではありません。参照外出は上記の確認状況の5件です。認証情報のファイルは閉じておきます。

Windowsでpytestの一時フォルダの権限による準備エラーが出る場合は、
[READMEの一時フォルダ用コマンド](../README.md#windows-pytest-temporary-folder-permissions)を使い、
その実行結果を録画します。開発用サンドボックスでの成功は本人のターミナルでの成功とは区別します。

11月19日にAlexが共有したスクリーンショットでは、固有の一時保存先と結果キャッシュ無効化を使い、
本人の通常ターミナルで**145件通過、58.24秒**を確認しました。この完了結果をテスト画面として使えます。

## 録画前の準備

[README](../README.md) の起動手順を使います。環境と時刻表データを用意し、初回だけ `setup_demo.py`、
次に `prepare_demo.py --db data/lwd.sqlite --store data/app.sqlite`、
`serve.py --romaji --store data/app.sqlite` を実行します。完全な PowerShell コマンドは上の英語版にあります。
**http://localhost:8000/** を開きます。

`secrets/demo-accounts.txt` はサインインの前に手元で確認し、録画前に閉じます。Gitの対象外で、動画の素材にはしません。
既存のアカウントを上書きしないため、セットアップを繰り返しません。交通の時刻はすべて日本時間です。
ボストン時間は作業記録の時刻だけです。

11月19日に確認したGTFSを使います。取得日時とSHA256は[確認記録](units/midpoint-reference-checks.md)にあります。
同じ版のZIPと取得記録を残し、`fetch_gtfs.py --from-disk` で再取り込みして基準結果を作ります。
新たな取得では同じ内容になる保証はありません。テストは最後の通し練習で実行した結果を映し、古い件数を読み上げません。

## 実演6カット（編集の目安70秒）

1. **2:30〜2:40：住民でサインイン・入力。** `resident-a` でサインインし、パスワードは映しません。
   みのりが丘３番街→ベイシアモール入口、**2026/11/17**、**09:00以降発、13:00までに帰宅、用事60分、
   家側徒歩5分、目的地側徒歩5分**。人が確認したhc-001の徒歩版です。
2. **2:40〜2:50：入力確認。** 2つの徒歩時間と日本時間を含めた確認画面を見せ、確定して計算します。
   入力確認は、まだ計算していない経路の結果ではありません。
3. **2:50〜3:05：結果と根拠。** **09:13に家を出る、バス09:18→09:47、用事09:52〜10:52、帰り12:07→12:28、
   帰宅12:33** を見せます。結果、出典・取得日・有効期間、徒歩の前提を指します。架空の結果を保存し、自分の一覧を開きます。
4. **3:05〜3:15：役割の制限。** 住民のまま `/planner` を直接開き、拒否されることを示します。
   メニューが隠れているだけではありません。APIや他人の保存記録の制限は別途テストし、この1画面だけですべて証明したとは言いません。
5. **3:15〜3:25：担当者と基準結果。** ログアウトし、パスワード入力は映さず `planner` でサインインします。
   保存した基準の地図と表を開きます。住民個人の記録ではなく、参照5件と時刻表から作ったものであること、版と作成・出典情報を示します。
6. **3:25〜3:40：結果の違い。** 成功例と並べて、hc-002の土曜の帰り便の失敗、hc-005の有効期間外を見せます。
   不明はその日付をデータがカバーしていないという意味です。地図は公開された路線と停留所で、徒歩経路や実際の需要ではありません。

入力や切替に時間がかかる場合、実際の操作の間を編集で短くします。入力と結果を見せ、動く画面の代わりにモックを使いません。
CLIを予備として使う場合は英語版のコマンドを参照してください。保存済みhc-001は**徒歩0分・帰宅12:28**なので、
上のフォームの徒歩5分・帰宅12:33と違います。入力条件を明示します。

## 表現の注意

- **Risksの範囲：** “This midpoint version”は現在の中間実装です。直通便と未確認の入力徒歩は中間の制限ですが、
  1外出1目的地は授業版の意図した範囲です。最初の失敗理由だけを示す挙動には最終までの変更の約束はありません。
  対象範囲・有効期間・時刻表上の成立と実際の移動の違いは中間以降も残ります。第2段落は12月3日の主な完成リスクとして、
  残る機能の統合と、独立した外出照合・権限テスト・利用者の意見のための時間確保を扱います。
  両方の段落を上のナレーションと所要時間の合計に含めています。
- 記録つき5件、**人の確認2件、Codexが出典を調べた3件は人の確認未了**。未見の評価を済ませたとは言いません。
- ローカルのログイン・役割、本人用の架空外出の保存、基準地図を示します。一般公開、AIツールの権限、シナリオ変更の権限は別です。
- 現在はPythonの説明です。AI、運賃、乗り換え、変更比較、R9は今後です。担当者の参照ケースの表はR9ではありません。
- 11/18 22:06の決定どおり、Risksに「最初の失敗理由だけ」を残します。
- 地図の安中市GTFS（CC BY 4.0）の出典表示を残します。実線は公開形状です。使える形状がない場合の破線は、停留所の模式的な
  接続であって道路形状ではないと明記します。座標が欠けたところは線を切り、地図に置けないケースも表で示します。

## 経緯

### 2026-11-19 07:25:19.562 — 2段落のRisksナレーションを採用

- **問い：** Alexが中間の限界と12月3日の完成リスクを説明する最終文面を提示した。
- **検討：** 第1段落にmidpointを加え、第2段落に27語追加。Risksは51→79語、全体は590→618語となり、実測の速度ではRisks約34秒・全体約4:22。
- **決定：** 英語は提示された2段落をそのまま採用し、日本語も対応させる。Risksを3:40〜4:15、Next stepsを4:15〜4:50とし、上限まで10秒を残す。
- **本文変更：** Risks・画面メモ・範囲の説明と、現在の語数・時間の見積もりを更新。それ以前の部分とアプリのコードは変更しない。

### 2026-11-19 07:22:55.321 — 引用されたRisksの範囲とテスト画面を確認

- **問い：** Alexが既存のRisks説明と、通常ターミナルで成功したテスト画面を提示した。
- **検討：** 中間の実装制限、授業の意図した範囲、継続するデータ上の限界、完成のリスク。画面には145件通過・58.24秒とある。
- **決定：** ナレーションと時間は維持し、“This version”の範囲を説明。今後のリスクへつなぐ文は任意の追加として時間外に示す。提示の結果をテスト録画の根拠として扱う。
- **本文変更：** 範囲の注意と本人のテスト成功を記載。アプリのコードは変更しない。

### 2026-11-19 06:35:19.067 — Codeの録画手順を具体化

- **問い：** どのコードを映し、関数・権限・テスト結果をどう録画すればよいか。
- **検討：** 既存の50秒枠、現在の関数位置、読める分量、自動テストと参照外出の確認件数の違い。
- **決定：** ファイルと行番号を指定した5カットで、役割・所有者の制御を示す。別ターミナルでpytestを実行し、最後に有効期間外を不明とする分岐を映す。
- **本文変更：** 両言語にVS Codeの移動方法・時間配分・テスト録画手順を追加。ナレーションと全体時間は維持し、アプリのコードは変更しない。

### 2026-11-19 05:53:51.906 — Alexの実測に基づいて約1分追加

- **問い：** 試し読みが3:10だったので、約1分のナレーションを追加する。
- **検討：** 448語を3:10で読むと約141.5語／分。以前の仮の時間枠へ機械的に1分を足すのではなく実測を使う。
- **決定：** Codeにテストと不明、Demoに基準の意味と出典、Next stepsにシナリオの改善・悪化を加え、計142語追加。同じ速さなら約4:10で、実際の録画は再確認する。
- **本文変更：** 両言語に追加文を統合・太字化し、読み上げ時間と4:40の編集目安を区別。Code・Demo・Risks・Next stepsと実演6カットを再配分。機能は変更しない。

### 2026-11-19 05:41:27.762 — Technologyを教材と現状の実装に合わせる

- **問い：** 教材と提示された構成説明を使い、30秒のTechnologyを改める。
- **検討：** Lesson 3〜4のWeb構成、7のデータ層・権限、8のSQLite/Python、9〜10のRAG、12の評価と、WSGI・RAGなし・LLMなし・シナリオ未実装という現状。
- **決定：** 実装した技術・開発ツール・テストを67語で説明し、RAG/AIは今後と明示。詳しい流れと教材リンクは画面メモへ。
- **本文変更：** 両言語のTechnology・教材対応・図の表記を更新し、30秒を割り当てて後のカットをずらし、全体4:40に変更。アプリのコードは変更しない。

### 2026-11-19 04:55:58.226 — ODPTへの流れと既存ツールの不足部分を説明

- **問い：** ODPT Challengeの説明と授業から応募への流れを加え、提案2枚目を使ってPitchを具体化する。
- **検討：** 提案は既知の機能と通しの判定が未確認であることを区別している。動画は約4分、最大5分とユーザーが指定。
- **決定：** Introductionを30秒、Pitchを40秒に拡張し、それ以降の説明と75秒の実演は維持して全体4:35を目指す。
- **本文変更：** 両言語の説明と区間・実演時刻を更新。「未確認」を残し、時刻表変更の比較は今後の計画と明記。

### 2026-11-19 — 実装したローカルの中間の流れを実演する

- **問い：** 11/17のコマンド中心の案を、住民・担当者の実装と現在の12/3の目標に合わせる。
- **考えたこと：** 7つの部分を保ち実際の操作に時間を配分する。出典確認と人の確認、完成した機能と目標を区別する。
- **決めたこと：** 上の4分構成で、権限の境界、入力確認、結果の出典、本人用の保存、保存した基準地図と表を見せる。
  最初の理由だけを示す限界を残す。
- **本文の変更：** 説明文、実演手順、準備、現在の限界と最終目標。
