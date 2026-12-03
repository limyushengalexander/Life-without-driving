# Final video recording guide

Use this guide for the December 3 class video: the problem, technology, code, working demonstration and important limitations. The main sequence is a complete resident outing, optional purpose and explicit sharing, followed by the planner's separate grouped reports and fixed-input comparisons of benefits and harm. Current validation records live in [plan.md](plan.md#current-status); the [midpoint recording guide](midpoint-video.md) remains the historical November deliverable.

English narration first; Japanese translation below. The main English script is **469 words** (whitespace count). At Alex’s earlier measured pace (448 words in 3:10), this is approximately **3:19 of speech**, before pauses. The earlier section timestamps are rough placeholders: the expanded introduction and revised 40–45-second closing need retiming in the edit. Replace the old ending rather than adding another segment; rehearse the whole video and trim narration or pauses to keep near the professor’s approximately 3:30 target.

## Timed script and screen sequence

### 0:00–0:20 Problem

> For someone who no longer drives or does not drive, reaching an appointment is only half the problem. They need time there and a way home. Life Without Driving checks  complete outings and helps transportation planners see the effects of timetable changes. It connects our 1.125 class project with the Japan ODPT Challenge 2026, a competition to build services using public transport open data to address local mobility problems. The class deliverable builds and tests the core journey engine and resident and planner workspaces. After the December final, we plan to extend that foundation into the ODPT deliverable. Our first study area is Annaka, Japan.

**Show:** Show a simple title, **Life Without Driving — MIT 1.125 final project**, with the existing Annaka map and **outward → activity → return**. Keep this to one screen.

### 0:20–0:45 Technology

> The interface uses HTML and CSS, with Python and SQLite behind it. Published GTFS schedules supply bus times and service dates. Code calculates journeys and fares. Claude, through MIT Parley, explains calculated evidence. If the AI is unavailable or an answer fails our checks, a fixed explanation keeps the result usable.

**Graphic:** [Slide-ready PNG (1920 × 1080)](assets/final-architecture.png) · [Editable SVG](assets/final-architecture.svg).

**Show:** Show a small architecture graphic: **HTML/CSS → Python WSGI → data layer ↔ SQLite**, with loaded timetable/inputs sent to **journey engine → structured result**; a separate branch sends prepared results to **Claude via MIT Parley → checks → explanation or fixed fallback**. Caption development tools **Codex / Claude Code**, testing **pytest**. The recorded configuration is `claude-opus-5-5`; do not display `.env`.

### 0:45–1:35 Resident demonstration and sharing

> Here I select a hospital visit for December third: a ten o’clock appointment, one hour there, and home by one. Purpose describes the outing; it does not change the journey calculation. I review and calculate. The bus arrives at nine fifteen, and I’m home at eleven fifty-seven. Cash fares total six hundred yen, or five hundred with the published day pass. I can save privately, or explicitly share this coarse summary with the planner. Saving alone shares nothing. Opening the planner page while signed in as a resident is denied.

**Show:** Start as `resident-a` with the clinic inputs below already filled and **Outing purpose → Hospital visit** visible. Show **Review → Confirm & calculate**, then **09:15 arrival**, **10:00–11:00 activity**, **11:57 home**, **¥600 cash / ¥500 pass**. Briefly show an actual explanation with its heading retained. Scroll to **Help the planner understand outing needs**, show the coarse summary and press **Share with planner**; retain the actual success or already-shared message. Show the separate **Save to my outings** control without spending time reopening the record. End with a brief real **Forbidden** shot from `/planner` while still resident. Cut typing and loading waits.

### 1:35–2:25 Planner reports and timetable comparisons

> The planner can group those shared checks by purpose, area or departure time. Groups below five are hidden. These submissions are separate from the generated samples and the sixteen reference outings used for timetable comparisons. Removing the eleven thirty-five North Shuttle makes two reference outings worse. Adding the evening trip on Saturdays improves one. Unchanged and unresolved outcomes remain visible. Each comparison keeps the outing inputs fixed and changes a timetable copy. I can inspect the before-and-after reasons, ask for an explanation and download the evidence.

**Show:** Cut to `planner`. Spend about 8 seconds on **Analytics → Area patterns → Resident-shared checks → Outing purpose** and the actual shown/hidden counts. Use a visible group only if enough distinct reports were submitted; otherwise show the suppression message truthfully. Briefly show the separate **16-reference baseline: 8 / 7 / 1**. Open **Timetable changes → Try a prepared change**: **Remove the 11:35 KS trip → Compare**, showing **0 improved / 2 worsened / 13 unchanged / 1 unresolved** and the return-deadline reason for **hc-001/tc-001**. Then **Add the 18:05 KS trip on Saturdays → Compare**, showing **1 / 0 / 14 / 1** and **hc-002**. Briefly retain the actual comparison-explanation heading, then download and open real JSON at `comparison.counts` and its feed/baseline identity. Do not suggest that shared reports drive these reference-set comparisons.

### 2:25–2:55 Code and evidence

> In the code, check_outing connects the outward journey, activity and return deadline. Report aggregation filters the data version and hides small groups before returning planner evidence. Twenty-one human-reviewed journey cases agree with their recorded expectations, including five held out. Automated tests separately check calculations, reporting, permissions and fallback behavior.

**Show:** Use two enlarged excerpts: about **8 seconds** on `check_outing` where it connects activity and the return deadline, **8 seconds** on `get_grouped_reports` where it filters the feed and suppresses groups below five, **7 seconds** on the human-check record, and **7 seconds** on a genuine completed pytest summary. Caption **21 human-reviewed cases = 16 development + 5 held out** separately from the actual software-test count. Search by function name because line numbers move.

### Final 40–45 seconds — Validation, limitations and ODPT

> We’ve delivered the core class milestones. All five acceptance checks pass within their recorded scope, and the latest recorded automated run passed all 476 tests. These results still cover selected buses and valid dates, with supplied or estimated walking. Grouped checks are not people, and AI remains fallible. A timetable result is not a travel guarantee. We’re now preparing for the Japan ODPT Challenge: assessing Anna-car data, defining the ride-log scope and preparing a public demo. The class project gives us a tested foundation for that next stage.

**Graphic:** [Editable PowerPoint](assets/final-validation.pptx) · [Closing PNG (1920 × 1080)](assets/final-validation.png) · [Editable SVG](assets/final-validation.svg).

**Show:** Replace the old closing with this evidence graphic. Use the full-width table: **Criterion / result → Proposed pass condition → What we did — evidence supporting Pass**. Trace each condition to its evidence across the same row, keeping **within their recorded class scope** visible. The separate **476 passed** line is the latest recorded software run; use the actual terminal footage from the preceding code shot and update the asset if a newer run changes the count. End on **Preparing for the Japan ODPT Challenge**. Retain the limits footer and the access-control row’s AI-action-tool **not applicable** statement. The core build milestones refer to delivered outputs, not proof that every original deadline was met or that the final video/submission is finished. Anna-car depends on data availability, and ride-log scope still needs definition. The original three tester sessions and 20-answer AI acceptance set apply to their recorded versions, not every later feature.

## Recording setup

Use the existing server and audited 16-case baseline. Keep the feed, outing inputs and baseline fixed while recording. Use cuts between real actions and account changes; do not spend video time entering passwords, waiting for the AI, or typing the entire form. Record the explanation actually returned: retain the **AI explanation** or **Fixed explanation** heading. Do not present a fixed answer as live AI.

Close `secrets/demo-accounts.txt`, `.env` and any credential-setting screens before capturing the browser or editor. Keep credentials out of the recording.

### Clinic input card

This is `tc-006`, the same resident case used in the guided rehearsal. All travel dates/times are Japan local time.

| Input | Value |
|---|---|
| Date | 2026-12-03 |
| Origin | 松井田四つ角 — Matsuida Yotsukado |
| Destination | 碓氷病院前 — Usui Byoin Mae |
| Earliest departure | 08:30 |
| Appointment | 10:00 |
| Activity | 60 minutes |
| Home by | 13:00 |
| Walking | 0 minutes at home and destination; supplied assumptions |
| Maximum transfers | 0 for this demonstration |
| Budget | Leave blank |
| Outing purpose | Hospital visit; reporting metadata, with no effect on journey times |

Ask **“Can I attend my appointment and be home in time, and what would it cost?”** on the calculated result page, before saving. The saved-record page has no question box. Expected outward bus: **09:03–09:15**; activity **10:00–11:00**; return **11:46–11:57**. The ¥500 pass comes from retained official fare guidance; the walking inputs do not establish that no walking is physically needed.

For the planner's cut scenario, ask **“Which outings became worse, and why?”**. If explaining the sample area groups as an extra shot, use **Analytics → Ask about these results**, select **Sample checks** with **Reference outings + Origin area**; the standalone groups page has no AI question box. Expand **Evidence used** only when showing the references. The 3:30 edit does not need every AI question or every download.

### Prepare the reporting shot

The default **Resident-shared checks** source is empty until explicit reports exist. A visible purpose group
needs five checks, not five people. To demonstrate the threshold, prepare four versions of the clinic example
above with **Hospital visit** and earliest departure **08:31, 08:32, 08:33 and 08:34**; review, calculate and explicitly
share each. Then record the **08:30** example as the fifth distinct input. These are prepared test inputs, not
five different residents or observed needs. The selected bus and arrival/home times are the same for these
inputs against the retained timetable. If prior reports already exist, keep them and show the actual counts;
do not promise exactly five or reset the account store merely for the shot.
Do not press Share repeatedly on identical inputs to manufacture five counts: duplicate submissions count once.
Keep the feed and 16-case baseline unchanged. A single new report can be shown honestly with a hidden-group
message; explain the threshold rather than presenting an empty table as a bug.

The generated dataset remains an optional alternate shot: explicitly select **Sample checks**, then Origin area
for **120 shown / 0 hidden groups**, or all three dimensions for **0 shown / 66 hidden groups**. The direct URL
is `/planner/groups?source=sample`. State that these are generated checks and never imply they came from the
resident sharing action. This alternate clip replaces footage; it is not an additional 20-second segment.

### Optional rehearsal for the additional planner features

Run these checks separately before choosing any additional footage. They are a new-feature rehearsal, not a rewrite of the original three tester sessions or the 20-prompt AI evaluation. Record the code/feed/baseline versions, action taken, actual outcome, assistance and any limitation; record live versus fixed explanations separately. Current results belong in [plan.md Current status](plan.md#current-status).

| Screen and action | What to verify and describe |
|---|---|
| **Timetable changes → Try your own timetable change** | Choose a published trip, select **Shift this trip's times**, enter **5** minutes and press **Compare change**. Record the selected trip and the actual four counts; do not assume an improvement. Check retained form selections, before/after reasons and the same baseline/outing inputs. Download and open the comparison evidence. Removing a trip or adding a same-time copy on a chosen service day are alternative controls, not changes to the published timetable. |
| **Find options** | Use the same trip and a **15-minute** range, then **Compare options**. Show the actual candidate count and the complete improved/worsened/unchanged/unresolved columns. The bounded search compares the two prepared scenarios plus feasible shifts of this trip in five-minute steps, up to the selected range (maximum 30 minutes; at most 14 candidates). Code ranks by most improved, then fewest worsened, with a stable scenario-ID tie-break. This is not a global timetable optimum, passenger forecast or operating-feasibility study. |
| **Find options → Explain ranked options** | Retain the actual **AI explanation** or **Fixed explanation** heading. The explanation receives the **highest-ranked candidate's comparison**, not the full ranking; it cannot establish why that candidate outranks every other one. Check its statements against that comparison, keep unresolved cases visible, and open the options evidence download. A fallback is usable evidence of fallback behavior, not a live-AI pass. |
| **Analytics bottom → Annaka: official population and commuting context** | After explanations and evidence/source details, show the **2020 Census** year, **people** units and official source links. These citywide historical figures are separate from generated checks; they are neither 2026 population estimates nor bus ridership, and do not measure residents helped by a scenario. There is no need to read all four numbers aloud. |
| **Analytics → Routes and stops** | Pan and zoom the single map with GTFS route lines and neutral stops over OpenStreetMap streets, then try **Reset map view**, retaining attribution. It shows public geographical context, not a selected journey, outcomes or a calculated walking route. If street tiles fail, record that and show the retained vectors; if JavaScript is unavailable, use the SVG fallback without claiming street tiles loaded. |

Keep the main edit near **3:30**. Optional new-feature footage should **replace**, rather than extend, an extended JSON/code shot: at most 10–15 seconds for the custom control or ranked table, with a brief city/street-map cut if useful. Suggested optional line: *“I can also test a change I define. Code ranks a bounded set of options, and AI explains the leading option's calculated effects.”* Retime the complete video after any substitution; preserve both prepared scenario outcomes and the limitations.

### Code shots

Prepare enlarged, readable editor tabs. Search for the function names if line numbers move. Speak about the engineering choice, not individual Python statements.

| Use | File and function | Engineering choice to explain |
|---|---|---|
| Main journey shot | [journey.py](../src/lwd/engine/journey.py), `check_outing` | Show the activity/appointment and return-deadline calculation, not the whole function. |
| Main reporting shot | [reports.py](../src/lwd/data/reports.py), `get_grouped_reports` | Server-side planner permission, selected feed, coarse aggregation and suppression before returning evidence. |
| Optional AI replacement | [explain/__init__.py](../src/lwd/explain/__init__.py), `_ask` | Parse and check the response; fall back to fixed text. These checks are partial, not a proof of every sentence. |
| Optional comparison replacement | [workflows.py](../src/lwd/web/workflows.py), `compare_snapshot` | Keep saved inputs and before-results, apply a change to the timetable copy, then calculate after-results. |

Use two readable snippets in the main edit. The extra excerpts are alternatives, not four more shots to squeeze into the video.

### Validation captions and limits on claims

- Human evidence: **21 human-reviewed cases = 16 development + 5 held out**, agreeing on the recorded expected fields. Link the reference-check worksheet and held-out first-run record; this does not mean every possible outing is correct.
- Software evidence: use the genuine completed test run for the code being recorded, with its version and scope in [plan.md Current status](plan.md#current-status). Older runs, including November 27's 322 passes and subsequent focused runs, are historical evidence and overlap; do not sum them or use them as verification of the new reporting flow. Never manufacture a terminal screenshot or present a previous run as fresh.
- If showing AI evaluation, use the [November 29 human-review index](../evals/results/r8-final-human-review-20261129.json): **20 correct / 0 missing / 0 invented / 0 wrong**, covering all 20 prompts. It combines 19 answers from the completed two-stage evaluation with the separately rechecked and human-approved p15 answer. The original p15 remains retained and excluded from this index. This is a completed human review of recorded answers, not a fresh single-batch run or proof that all 20 were rerun with the latest instructions.
- Preserve **19 correct / 1 missing / 0 invented / 0 wrong** for the historical November 25 evaluation. The revised fallback has separate regression evidence and Alex's acceptance; neither that change nor the November 29 review rewrites the historical scores. Detailed evaluation evidence can stay in the repository rather than the main edit.
- The direct `/planner` denial demonstrates one UI boundary; wider API/ownership checks are in tests. There are no AI action tools to claim tested.
- Use only actual user-session and fresh-install outcomes recorded in [plan.md Current status](plan.md#current-status). Attribute reported outcomes accurately, including confusion and help given. The original three tester sessions and 20-prompt evaluation do **not** validate later custom changes, bounded options, city context, street-map integration or purpose/reporting. Record follow-up separately; do not extend old acceptance claims to additions.
- The runtime is **Python WSGI**, not FastAPI. AI receives prepared structured evidence; do not claim RAG/vector retrieval. The two prepared comparisons use the 16 reference outings, not the shared report aggregates. AI explains supplied results and does not change the timetable. Reports are explicitly shared checks; samples are generated checks; neither is measured demand or automatic aggregation of private saves. k=5 is a display threshold, not a proof of anonymity.

If the first recording is long, cut a second AI answer, long JSON scrolling, extra code excerpts or an extended title. Keep the clinic result, both scenario effects, the distinction between test counts, and the important limitations.

## Decision log

### 2026-12-02 23:04:39.183 (Boston) — Provide the closing table as PowerPoint

- **Request:** provide the revised condition/evidence table in PowerPoint.
- **Editing choice:** retain the one-slide 16:9 design and all evidence/limits, using a native editable table and editable text; include the closing narration and evidence references in speaker notes.
- **Body changes:** link the PPTX alongside the existing graphic formats. The spoken narration, accepted scope and underlying validation records are unchanged; this is a format conversion, with no new design decision.

### 2026-12-02 22:19:12.006 (Boston) — Link each proposed condition to its evidence

- **Request:** redo the closing table to show the proposed pass condition for each of the five criteria and what supports Pass.
- **Editing choice:** use a full-width, three-column table with the original 20–30-case target and the other four original conditions, followed by concise recorded evidence. Keep the access-control AI-tool portion explicitly not applicable and the 476 automated tests separate from human journey/AI counts.
- **Body changes:** replace the closing SVG/PNG and revise its screen directions; keep the spoken narration, existing acceptance scope, recorded versions and ODPT preparation wording unchanged. This is a presentation edit, with no new tests or software-design decision.

### 2026-12-02 21:46:59.661 (Boston) — Close with class evidence and ODPT preparation

- **Request:** show achieved milestones, passed tests and preparation for the ODPT challenge in the final part.
- **Editing choice:** show the delivered core build outputs and five acceptance checks within their recorded scope, with the latest recorded automated run separate from the human cases; do not imply every original deadline or final submission is complete.
- **Body changes:** replace the ending with a 40–45-second evidence/limits/ODPT close and a linked PNG/SVG; preserve the user's English introduction, align its Japanese translation and recalculate the narration length. No new acceptance test or software-design decision is made by this recording edit.

### 2026-12-02 12:32:31.366 (Boston) — Select the updated resident-to-planner story

- **Request:** walk through the revised workspaces, choose footage, and update the final video to cover problem,
  technology, code, working demonstration and limitations.
- **Editing choice:** put purpose, explicit sharing and source-specific planner groups into the main story;
  retain both prepared scenario effects, two readable code excerpts and bounded evidence claims. Custom options,
  city statistics and the 120-sample comparison are optional replacements, not more material to squeeze in.
- **Body changes:** a 389-word main English script with a matching Japanese translation, 3:30 timeline and
  preparation guidance that distinguishes a visible shared group from suppression. Screen-verification outcomes
  and any remaining work belong in plan.md, not this guide; historical evaluations are unchanged.

### 2026-12-02 12:16:28.133 (Boston) — Select the sample source for the existing grouped shot

The new explicit resident-report flow changes the default grouped source. Keep the 120-check shot and its
recorded figures by selecting Sample checks, and offer an optional purpose/share clip with k=5 explained.
The main narration and historical evaluation evidence are unchanged; design authorization is D-58.

### 2026-12-02 08:12:36.265 (Boston) — Show the combined map (D-56)

- **Clarification:** Alex requested the street map and route/stop diagram as one overlaid view.
- **Recording change:** The optional map shot now pans and zooms GTFS lines and neutral stops over OSM streets,
  with visible attribution. Record tile failure or SVG fallback accurately. Keep the timed narration and earlier
  evidence unchanged; design detail and authorization are in the workspace unit and build brief.

### 2026-12-02 07:15:03 — Align recording directions with the revised planner screens

- **Question:** how should the existing 3:30 guide follow the new navigation and optionally show additional planner features without extending earlier validation claims?
- **Process:** keep the timed main story and both prepared scenario outcomes; update screen directions to Analytics, Timetable changes and Find options; add a separately recorded optional rehearsal and replacement-shot guidance.
- **Body changes:** name the current controls in both languages, distinguish the highest-ranked candidate explanation from a full ranking explanation, and keep 2020 city facts, online street context and new-feature checks separate from the earlier tester and AI records. This is a recording procedure; design decisions and validation status are maintained in their existing documents.

### 2026-11-27 18:23:08.790 — Draft the final video rundown

- **Question:** which script and working screens best meet the professor's approximately 3.5-minute final brief?
- **Considered:** the midpoint's longer, partly future-facing narration versus a concise final demonstration; readable code versus rapid file switching; recorded validation versus unfinished human checks.
- **Process:** use a 403-word English script with a 3:30 editing guide, center the two scenario effects, and retain concrete resident, evidence and limitation shots. Record the Japanese translation alongside it. This is a recording choice within existing scope, not a new design decision.
- **Body changes:** create a separate final guide so the submitted midpoint record remains intact; link this guide from README and the prompt log. Completion records remain in README.

# 最終動画の録画ガイド

12月3日の授業の動画用です。課題、技術、コード、動く実演、重要な限界を示します。住民の外出全体、任意の目的と明示共有から、担当者の別枠の集計と固定入力での利益・不利益の比較へ進みます。現在の検証記録は[plan.md](plan.md#今の状態)、中間の記録は[midpoint-video.md](midpoint-video.md)です。

英語の主原稿は空白区切りで469語です。以前の実測448語・3分10秒と同じ速さなら発話だけで約3分19秒です。前半の各時刻は仮の編集目安です。長くなった導入と最後の40〜45秒を含めて時間を合わせ、締めは追加ではなく置き換えてください。全体を通読・計測し、教授の約3分30秒という目安に向けて発話や間を調整します。

## 時間割と原稿の日本語訳

### 0:00–0:20 課題

> 運転しなくなった人や運転しない人にとって、予約先へ行くことは問題の半分です。現地で用事を済ませる時間と、帰宅する手段も必要です。Life Without Drivingは外出全体を判定し、交通計画担当者が時刻表変更の影響を確かめられるようにします。これは1.125の授業プロジェクトを、公共交通オープンデータを使って地域の移動課題を解決するサービスを競うJapan ODPT Challenge 2026へつなぐものです。授業では経路計算エンジンと住民・担当者のワークスペースを構築・検証し、12月の最終発表後にその基盤をODPTの成果物へ発展させる計画です。最初の対象地域は日本の安中市です。

**画面：** 題名、既存の安中の地図、「行き→用事→帰り」を1画面で見せます。

### 0:20–0:45 技術

> 画面はHTMLとCSS、その裏でPythonとSQLiteを使います。公開GTFSからバス時刻と運行日を得ます。経路と運賃はコードが計算し、MIT Parley経由のClaudeは計算済みの根拠を説明します。AIを利用できない場合や回答が検査を通らない場合も、定型文で結果を使えるようにします。

**画面：** HTML/CSS→Python WSGI→データ層とSQLite、読み込んだ時刻表・入力→エンジン→構造化した結果、別の枝に計算済みデータ→MIT Parley→検査→説明または定型文。開発ツールCodex/Claude Code、テストpytestを小さく表示します。記録したモデルはclaude-opus-5-5ですが、.envは映しません。

### 0:45–1:35 住民の実演と共有

> 12月3日の通院を選びます。予約は10時、滞在は1時間、帰宅期限は13時です。目的は外出の説明で、旅程計算は変えません。確認して計算すると、バスは9時15分に着き、11時57分に帰宅できます。現金運賃は合計600円、公開されている1日券なら500円です。本人用に保存するか、この粗い要約を明示的に担当者と共有できます。保存だけでは共有しません。住民のまま担当者の画面を開くと拒否されます。

**画面：** resident-aの入力済みフォームでOuting purpose→Hospital visitを見せ、Review→Confirm & calculate。到着09:15、滞在10:00–11:00、帰宅11:57、現金600円／パス500円を拡大します。実際の説明を見出し付きで短く示し、Help the planner understand outing needsの粗い要約からShare with plannerを押します。成功または共有済みの実メッセージを残し、別のSave to my outingsも示しますが、保存後の再表示には時間を使いません。住民のまま/plannerを開いたForbiddenで締め、入力や待ち時間は切ります。

### 1:35–2:25 担当者の報告集計と時刻表比較

> 担当者は共有された判定を目的・地域・出発時間帯でまとめられます。5件未満の群は隠します。共有は生成サンプルや、時刻表比較に使う参照外出16件とは別です。11時35分の北シャトルを除くと参照外出2件が悪化し、夕方の便を土曜に追加すると1件が改善します。不変と未解決も見えるままです。各比較は外出入力を固定し、時刻表のコピーを変更します。前後の理由を確かめ、説明を求め、根拠をダウンロードできます。

**画面：** plannerへ切り替え、Analytics→Area patterns→Resident-shared checks→Outing purposeの実際の表示・非表示件数に約8秒。十分な報告がある場合だけ表示群を使い、未満なら抑制メッセージを事実どおり示します。参照16件の8/7/1を短く示し、Timetable changesでRemove the 11:35 KS trip→Compare、0/2/13/1とhc-001/tc-001の帰宅期限の理由を見せます。続いてAdd the 18:05 KS trip on Saturdays→Compare、1/0/14/1とhc-002。実際の説明見出しを残し、JSONのcomparison.countsとフィード・基準識別を開きます。共有報告をこの参照集合の比較に使うとは説明しません。

### 2:25–2:55 コードと根拠

> コードのcheck_outingが行き、用事、帰宅期限を結び付けます。報告の集計はデータ版を絞り、小さい群を隠してから担当者の根拠を返します。人が確認した旅程21件は、未見の5件を含め、記録した期待値と一致しています。自動テストは別に計算、報告、権限、定型文への切替を確認します。

**画面：** check_outingの用事と帰宅期限の部分を約8秒、get_grouped_reportsのフィード指定と5件未満の抑制を8秒、人の照合記録を7秒、実際のpytest結果を7秒。人の21件（開発16＋未見5）と実際のソフトウェアテスト数を分け、移動する行番号でなく関数名で探します。

### 最後の40〜45秒 — 検証、限界、ODPTへ

> 授業の主要な開発マイルストーンを達成しました。5つの受入条件は記録された範囲で合格し、記録上の最新の自動テストでは476件すべてが合格しました。対象は選択したバスと有効期間内の日付に限られ、徒歩時間は入力または推定です。集計の判定件数は人数ではなく、AIも間違う可能性があります。時刻表に合う結果は実際の移動の保証ではありません。次は日本のODPTチャレンジに向けて、Anna-carのデータを調べ、乗車ログの範囲を定義し、公開デモを準備します。授業プロジェクトは、その次の段階のための検証済みの基盤です。

**図：** [編集可能なPowerPoint](assets/final-validation.pptx) · [終了画面PNG](assets/final-validation.png) · [編集用SVG](assets/final-validation.svg)。

**画面：** 以前の締めをこの図に置き換えます。全幅の表で「基準／結果→提案時の合格条件→合格を支える実施内容」を同じ行で対応させ、最後にODPTの次段階を示します。記録された授業版の範囲という条件と、アクセス制御のAI操作ツール部分は対象外という記載を残します。別行の476件は記録上の最新の自動テストで、人の21件とは別です。前のコード映像には実際の端末結果を使い、最新の実行で件数が変わったら図も更新してください。限界とAI操作ツールの対象外表記を残します。成果物が揃ったことは、元の全期限に間に合ったことや動画・提出の完了を意味しません。Anna-carはデータの有無に依存し、乗車ログの範囲は未定です。元の3人のテストと20回答のAI評価は、それぞれ記録された版の証拠です。

## 録画の準備

既存のサーバーと監査済み16件の基準を使い、録画中はデータ版・入力・基準を変えません。実際の操作の間を編集で短縮し、ログイン、全項目の入力、AI待ちを長く映しません。返ってきた回答の「AI explanation」または「Fixed explanation」を残し、定型文を実AIの回答として扱いません。録画前に`secrets/demo-accounts.txt`、`.env`、認証情報の設定画面を閉じます。

住民の入力はtc-006の条件に目的Hospital visitを加えます。日本時間の2026-12-03、松井田四つ角→碓氷病院前、出発可能08:30、予約10:00、用事60分、帰宅期限13:00、両端徒歩0分、乗換0回、予算は空欄。行き09:03–09:15、用事10:00–11:00、帰り11:46–11:57です。徒歩0分は入力前提で、実際の徒歩不要を証明しません。1日券500円は保存した公式運賃案内に基づきます。

保存前の計算結果で **“Can I attend my appointment and be home in time, and what would it cost?”** と質問します。保存済み画面には質問欄がありません。担当者の削減シナリオには **“Which outings became worse, and why?”** を使います。サンプルの地域AI説明を映すならAnalytics→Ask about these resultsで **Sample checks** と Reference outings + Origin area を選びます。独立した集計ページには質問欄がありません。根拠を見せる時だけEvidence usedを開きます。全AI機能や全出力を本編に収める必要はありません。

### 報告の映像を準備する

Resident-shared checksは明示報告がなければ空です。目的の群を表示するには5件必要で、5人という意味ではありません。
閾値を見せるなら、上の通院例で目的Hospital visitを選び、出発可能時刻だけ08:31、08:32、08:33、08:34に変えた4件を事前に確認・計算・明示共有します。
本番で08:30を5つ目の異なる入力として共有します。準備したテスト入力であり、5人の住民や観測した需要ではありません。
保存した時刻表では使う便、到着、帰宅は同じです。既存報告があれば残して実際の件数を示し、撮影のためにアカウント保存を初期化しません。
同じ入力のShareを何度押しても増えません。データ版と参照16件は固定し、1件だけを映す場合も抑制メッセージと閾値を事実どおり説明できます。

生成データは任意の差し替え映像です。Sample checksを明示的に選び、Origin areaなら表示120・非表示0、3項目なら表示0・非表示66を示せます。
直接URLは `/planner/groups?source=sample`。生成した判定と説明し、住民の共有から来た数字とは言いません。20秒を追加せず既存映像と置き換えます。

### 追加した担当者機能の任意リハーサル

追加映像を選ぶ前に、以下を別の確認として実施します。元のテスター3人のセッションや20問のAI評価を書き換えません。コード・フィード・基準の版、操作、実際の結果、支援、限界を記録し、実AIと定型文も区別します。現在の結果は[plan.md「今の状態」](plan.md#今の状態)へ記録します。

| 画面と操作 | 確認・説明する内容 |
|---|---|
| Timetable changes→Try your own timetable change | 公開便を選び、Shift this trip's times、5分、Compare changeを実行します。選んだ便と実際の4分類の件数を記録し、改善を前提にしません。選択値の保持、前後の理由、同じ基準と外出入力、実際の出力ファイルを確認します。便の削除や同時刻の別曜日への追加も、公開時刻表そのものの変更ではありません。 |
| Find options | 同じ便と15分の範囲でCompare optionsを実行します。実際の候補数と改善・悪化・不変・未解決の全列を示します。定義済み2変更と、その便の実行可能な前後5分刻みのずらしを範囲内（最大30分、候補は最大14件）で比較します。コードは改善最多、悪化最少、同点はシナリオIDで並べます。全時刻表の最適解、旅客予測、運行可能性の調査ではありません。 |
| Find options→Explain ranked options | AI explanationまたはFixed explanationをそのまま表示します。AIへ渡すのは最上位候補の比較で、順位表全体ではなく、全候補に対する優位性を証明できません。その比較と説明を照合し、未解決を残し、候補の出力ファイルを開きます。定型文はフォールバックの確認で、実AIの成功ではありません。 |
| Analytics最下部→Annaka: official population and commuting context | 説明と根拠・出典の詳細より後にある、2020 Census、単位people、公式出典を示します。市全体の過去の統計で、架空判定、2026年人口推計、バス利用者数、シナリオで助かる人数とは別です。4つの数値を全部読み上げる必要はありません。 |
| Analytics→Routes and stops | GTFS の路線と中立の停留所を OpenStreetMap の街路に重ねた1つの地図を移動・拡大し、**Reset map view** を試して、出典表示を残します。公開の地理的背景で、選択した旅程、成立・不成立の印、徒歩経路計算ではありません。街路タイルが読めなければその事実と残る線・点を示し、JavaScript が使えなければ SVG を使います。代替表示をタイル読込成功とは言いません。 |

本編は約3分30秒に保ちます。追加は長いJSON・コード画面の一部と置き換え、独自変更または順位表を10〜15秒以内にし、必要なら市の背景や道路地図を短く挟みます。任意の英語文は *“I can also test a change I define. Code ranks a bounded set of options, and AI explains the leading option's calculated effects.”* です。差し替え後は動画全体を計時し、定義済み両シナリオの結果と限界を残します。

コードは上の英語表のファイル・関数で探し、大きく読みやすくします。主な2箇所はjourney.pyのcheck_outingとdata/reports.pyのget_grouped_reportsです。
AIを重視する場合は後者をexplain/__init__.pyの_ask、固定入力の比較を重視する場合はworkflows.pyのcompare_snapshotへ置き換えられます。
移動する行番号に依存せず、2つの読める抜粋に絞ります。

## 検証の表示と主張の範囲

- 人による21件（開発16＋未見5）は記録した期待値の項目に一致した検証です。あらゆる外出の正しさの証明ではありません。
- 録画するコードに対する実際の完了済みテスト結果を使い、版と範囲は[plan.md「今の状態」](plan.md#今の状態)へ記録します。11/27の322件やその後の部分実行は過去の重複した根拠で、合算せず、新しい報告機能を検証したものとも扱いません。偽の端末画像を作らず、過去の実行を新規と説明しません。
- AI評価を映すなら[11月29日の人による評価索引](../evals/results/r8-final-human-review-20261129.json)を使い、全20問について**正しい20・不足0・捏造0・誤り0**と示します。2段階で完了した評価の回答19件と、別途再確認して人が承認したp15の回答1件を組み合わせています。元のp15は残し、この索引の採用対象からは外しています。記録済み回答の人による評価の完了であり、全20問を一度に新規実行した結果でも、最新の指示文で全問を再実行した証拠でもありません。
- 過去の11月25日の評価は**正しい19・不足1・捏造0・誤り0**のままです。定型文の修正は別の回帰確認とAlexの承認があり、その修正や11月29日の評価によって過去の採点を書き換えません。詳しい根拠はリポジトリに残して本編では省略できます。
- `/planner`の拒否はUIの1境界です。APIや所有者の検査は別のテストで、AIの操作ツールはありません。
- 代理利用者3人と独立再現は、[plan.md「今の状態」](plan.md#今の状態)に記録された実際の結果だけを使い、混乱や支援も含めて正確に示します。元の3人のセッションと20問のAI評価は、その後の独自変更、候補順位、市の背景、道路地図、目的と報告を検証したものではありません。追加確認は別記録とし、以前の合格を追加機能へ広げません。
- サーバーはPython WSGIでありFastAPIではありません。AIには構造化した計算済みの根拠を渡し、RAGやベクトル検索とは説明しません。準備した2比較は共有報告でなく参照外出16件を使います。AIは渡された結果を説明し、時刻表は変えません。報告は明示共有した判定、サンプルは生成した判定で、どちらも実測需要や個人保存の自動集計ではありません。k=5は表示閾値で、匿名性の証明ではありません。

長ければ2件目のAI説明、JSONの長いスクロール、追加のコード、長い題名を削ります。住民の結果、両シナリオ、テスト数の区別、重要な限界を残します。

## 決定ログ

### 2026-12-02 12:32:31.366（Boston）— 更新した住民から担当者への物語を選ぶ

- **依頼：** 更新した画面を通して映像を選び、課題・技術・コード・動く実演・限界を扱う最終動画に直す。
- **編集：** 目的・明示共有・出所別の担当者集計を主線へ入れ、両シナリオの効果、読めるコード2箇所、範囲を限定した根拠を残す。
  独自候補、市の統計、120件サンプルは任意の差し替えで、追加して詰め込まない。
- **本文：** 英語主原稿389語と日本語訳、3分30秒の時間割、共有群の表示と抑制を区別する準備を記載。画面の検証結果と残作業はplan.mdに置き、過去の評価は変えない。

### 2026-12-02 12:16:28.133（Boston）— 従来の集計映像はサンプルを選ぶ

明示的な住民報告により集計の既定の出所が変わるため、120件の映像ではSample checksを選び、従来の数値を使います。
任意で目的・共有の映像を加え、k=5を説明します。主原稿と過去の評価は維持し、設計の指示はD-58に記録します。

### 2026-12-02 08:12:36.265（Boston）— 統合した地図を映す（D-56）

- **明確化：** Alex は街路地図と路線・停留所図を1つに重ねるよう求めました。
- **録画の変更：** 任意の地図の映像では、出典を見える位置に残し、OSM 街路上の GTFS 路線と中立の停留所を一緒に移動・拡大します。
  タイルの読込失敗や SVG への切り替えは正確に記録します。時間付き原稿と以前の根拠は変えず、設計の詳細と指示は画面の単位と build brief に置きます。

### 2026-12-02 07:15:03（Boston）— 改訂した担当者画面に録画手順を合わせる

- **問い：** 既存の3分30秒ガイドを新しい画面移動に合わせ、以前の検証範囲を広げずに追加機能を任意で見せるにはどうするか。
- **手順：** 時間付きの主な話と両シナリオの結果を残し、Analytics・Timetable changes・Find optionsへ画面指示を合わせ、別記録の任意リハーサルと置換用の映像案を加えます。
- **本文変更：** 両言語で現在の操作名を使い、最上位候補の説明と全順位の説明を区別し、2020年の市の統計、オンライン道路地図、追加機能の確認を以前のテスター・AI記録から分けます。録画手順の更新であり、設計判断と検証状況は既存の担当文書に記録します。

### 2026-11-27 18:23:08.790 — 最終動画の構成を作成

- **問い：** 教授の約3分半の最終課題に合う原稿と動作画面は何か。
- **検討：** 長く将来計画も含む中間の原稿と、完成した結果に絞る実演。読みやすいコードと素早すぎる切替。記録した検証と未実施の人による確認。
- **手順：** 英語403語と3分30秒の編集目安を用い、2シナリオの影響を中心に住民・根拠・限界を具体的に示します。日本語訳を併記します。既存範囲での録画手順で、新しい設計判断ではありません。
- **本文変更：** 中間の提出記録を残して別の最終ガイドを作り、READMEとプロンプトログから参照します。完了状況はREADMEに記録します。
