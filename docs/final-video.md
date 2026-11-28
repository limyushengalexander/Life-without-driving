# Final video recording guide

Use this guide for the December 3 class video: the problem, implementation, working demonstration, engineering evidence and important limitations. The main result is the planner's comparison of benefits and harm, supported by a complete resident outing. Current validation records live in [plan.md](plan.md#current-status); the [midpoint recording guide](midpoint-video.md) remains the historical November deliverable.

English narration first; Japanese translation below. The English script is **403 words**. At Alex's earlier measured pace (448 words in 3:10), that is approximately **2:51 of speech**, leaving about **39 seconds** within 3:30 for pauses, clicks and cuts. These are editing targets, not measured final timings. Rehearse aloud and time the complete export.

## Timed script and screen sequence

### 0:00–0:20 Problem

> For someone who no longer drives, getting to an appointment is only half the problem. They also need time there and a way home. Life Without Driving checks that complete outing in Annaka, Japan, and lets planners test how timetable changes affect it.

**Show:** Show a simple title, **Life Without Driving — MIT 1.125 final project**, with the existing Annaka map and **outward → activity → return**. Keep this to one screen.

### 0:20–0:45 Technology

> The interface uses HTML and CSS, with Python and SQLite behind it. We import public GTFS schedules and service calendars, and retain their source and version. Code calculates journeys and fares. Claude, accessed through MIT Parley, explains the supplied results with evidence references. If an answer fails our checks, the app shows a fixed explanation.

**Show:** Show a small architecture graphic: **HTML/CSS → Python WSGI → data layer ↔ SQLite**, with loaded timetable/inputs sent to **journey engine → structured result**; a separate branch sends prepared results to **Claude via MIT Parley → checks → explanation or fixed fallback**. Caption development tools **Codex / Claude Code**, testing **pytest**. The recorded configuration is `claude-opus-5-5`; do not display `.env`.

### 0:45–1:25 Resident demonstration

> Here I’m checking a December third hospital appointment at ten, lasting one hour, with a one o’clock return deadline. I review the inputs and calculate. The bus arrives at nine fifteen, and I’m home at eleven fifty-seven. Adult cash fares total six hundred yen; the published day pass costs five hundred. I can ask for an explanation and save this outing privately. Directly opening the planner page as this resident is denied.

**Show:** Start signed in as `resident-a`, with the clinic inputs below already filled. Show **Review → Calculate**, then highlight **09:15 arrival**, **10:00–11:00 activity**, **11:57 home**, and **¥600 cash / ¥500 pass**. Ask the short question below, show its heading and evidence fields, then save and reopen. Finish with a brief real **Forbidden** shot from directly requesting `/planner` while still resident. Cut typing and loading waits.

### 1:25–2:10 Planner demonstration

> The planner starts from sixteen reference outings. Removing the eleven thirty-five North Shuttle makes two previously successful outings fail their return deadline. Adding the weekday eighteen-oh-five trip on Saturdays helps one outing. The comparison also reports unchanged and unresolved cases. Each scenario changes a timetable copy while keeping the original outing inputs fixed, so we can see both benefits and harm. I can ask why the results changed and download the comparison, including its inputs and data version.

**Show:** Cut to the planner account. Show the **16-case baseline: 8 works by timetable / 7 no suitable journey / 1 unable to determine**. For the cut, highlight **hc-001 and tc-001**, their before/after results and **0 improved / 2 worsened / 13 unchanged / 1 unresolved**. For the Saturday addition, show **1 / 0 / 14 / 1**, highlighting **hc-002**. Briefly show the scenario explanation, then download and open one real scenario JSON; expand only `comparison.counts`, `inputs`, `feed.feed_version` and `baseline_id`. Keep the original baseline unchanged.

### 2:10–2:30 Grouped checks

> A separate view groups one hundred and twenty fictional outing checks. These are demonstration checks, not counts of residents or measured demand. Groups below five are hidden, and private saved outings do not update these generated examples.

**Show:** Show `/planner/groups` grouped by **area**, with **120 shown / 0 hidden groups**. Switch to **area + time band + purpose** and show **0 shown / 66 hidden groups**. Keep the caption **Fictional checks, not people; groups below 5 hidden** legible.

### 2:30–3:00 Code and evidence

> In the code, check_outing connects the outward journey, activity and return deadline. The explanation layer checks cited fields and selected facts before showing an AI answer. Twenty-one human-reviewed cases agree with their recorded expected fields, including five held-out cases. Automated tests separately cover journey logic, permissions and fallback behavior. These checks support the demonstrated scope.

**Show:** Use two readable code excerpts, then the recorded evidence: about **8 seconds** on `journey.py` lines 327–341, **8 seconds** on `_ask` lines 195–204, **7 seconds** on the human-check record, and **7 seconds** on a genuine completed pytest summary. Caption **21 human-reviewed cases = 16 development + 5 held out** separately from the software-test count.

### 3:00–3:30 Limitations and close

> The prototype covers selected bus services, one destination and at most one transfer each way. Home and destination walking times are supplied; transfer walking is estimated. Results depend on timetable validity, and only the first failure reason is shown. AI checks do not establish that every sentence is correct. This is a check against a published timetable, not a guarantee of actual travel.

**Show:** Use one limits slide: **Selected routes and valid dates; one destination; at most one transfer each way; supplied/estimated walking; first failure only; AI remains fallible**. End over the app with **Works by the published timetable ≠ guaranteed travel**. Keep the repository link visible without reading it aloud.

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

Ask **“Can I attend my appointment and be home in time, and what would it cost?”** on the calculated result page, before saving. The saved-record page has no question box. Expected outward bus: **09:03–09:15**; activity **10:00–11:00**; return **11:46–11:57**. The ¥500 pass comes from retained official fare guidance; the walking inputs do not establish that no walking is physically needed.

For the planner's cut scenario, ask **“Which outings became worse, and why?”**. If explaining area groups as an extra shot, return to **Baseline → Include grouped fictional checks: area**; the groups page itself has no AI question box. The 3:30 edit does not need every AI question or every download.

### Code shots

Prepare enlarged, readable editor tabs. Search for the function names if line numbers move. Speak about the engineering choice, not individual Python statements.

| Use | File and lines in this draft | What it proves |
|---|---|---|
| Main code shot | [journey.py](../src/lwd/engine/journey.py), `check_outing`, 327–341 | Activity starts after arrival/walking and the appointment; the return must reach home by the deadline. |
| AI shot | [explain/__init__.py](../src/lwd/explain/__init__.py), `_ask`, 195–204; fallback definition 170–180 | Parse and check the response; reject it to a fixed explanation. The checks are partial, not a proof of all semantics. |
| Optional replacement for the AI shot | [workflows.py](../src/lwd/web/workflows.py), `compare_snapshot`, 26–40 | Reuse saved outing inputs and before-results, apply changes to a day, then calculate after-results. |
| Optional supporting excerpt | [scenarios.py](../src/lwd/engine/scenarios.py), `apply_changes`, 72–89 | Return a changed timetable copy without altering the original. |

Use two readable snippets in the main edit. The extra excerpts are alternatives, not four more shots to squeeze into the video.

### Validation captions and limits on claims

- Human evidence: **21 human-reviewed cases = 16 development + 5 held out**, agreeing on the recorded expected fields. Link the reference-check worksheet and held-out first-run record; this does not mean every possible outing is correct.
- Software evidence: the README records **322 passed, no skips, November 27**, then **73 explanation/evaluation tests** after the prompt-only clarification. These runs overlap; never add their counts. Use a genuine saved terminal capture or run the README test command before recording and show its actual summary. Do not manufacture a terminal screenshot or imply a previous run is a fresh run.
- If showing AI evaluation, preserve **19 correct / 1 missing / 0 invented / 0 wrong** for the historical 20 prompts. The revised fallback has separate regression evidence and Alex's acceptance; it did not turn that historical run into 20/20. This detailed evaluation can stay in the repository rather than the main edit.
- The direct `/planner` denial demonstrates one UI boundary; wider API/ownership checks are in tests. There are no AI action tools to claim tested.
- Use only actual user-session and fresh-install outcomes recorded in README. Until results exist, do not say the three testers or independent reproduction passed. If they finish before recording, replace one validation sentence with the accurately qualified outcome and retime the section.
- The runtime is **Python WSGI**, not FastAPI. AI receives prepared structured evidence; do not claim a RAG/vector retrieval pipeline. These are two predefined timetable scenarios, not automatic service optimization. Groups are fictional checks, not measured demand or live aggregation of private resident saves.

If the first recording is long, cut a second AI answer, long JSON scrolling, extra code excerpts or an extended title. Keep the clinic result, both scenario effects, the distinction between test counts, and the important limitations.

## Decision log

### 2026-11-27 18:23:08.790 — Draft the final video rundown

- **Question:** which script and working screens best meet the professor's approximately 3.5-minute final brief?
- **Considered:** the midpoint's longer, partly future-facing narration versus a concise final demonstration; readable code versus rapid file switching; recorded validation versus unfinished human checks.
- **Process:** use a 403-word English script with a 3:30 editing guide, center the two scenario effects, and retain concrete resident, evidence and limitation shots. Record the Japanese translation alongside it. This is a recording choice within existing scope, not a new design decision.
- **Body changes:** create a separate final guide so the submitted midpoint record remains intact; link this guide from README and the prompt log. Completion records remain in README.

# 最終動画の録画ガイド

12月3日の授業の動画用です。課題、実装、動く実演、設計判断と検証、重要な限界を示します。中心は時刻表変更の利益と不利益の比較で、住民の外出全体の実演がそれを支えます。現在の検証記録は[plan.md](plan.md#今の状態)、中間の記録は[midpoint-video.md](midpoint-video.md)です。

英語原稿は403語です。以前の実測448語・3分10秒と同じ速さなら発話は約2分51秒、3分30秒内に操作・間・カット用の約39秒が残ります。下の時間は編集の目安であり、完成動画の実測ではありません。英語で通読し、書き出した動画全体を計測してください。

## 時間割と原稿の日本語訳

### 0:00–0:20 課題

> 運転しなくなった人にとって、予約先へ行くことは問題の半分です。現地で用事を済ませる時間と、帰宅する手段も必要です。Life Without Drivingは、日本の安中市でこの外出全体を判定し、担当者が時刻表変更の影響を確かめられるようにします。

**画面：** 題名、既存の安中の地図、「行き→用事→帰り」を1画面で見せます。

### 0:20–0:45 技術

> 画面はHTMLとCSS、その裏でPythonとSQLiteを使います。公開GTFSの時刻と運行日を取り込み、出典と版を保持します。経路と運賃はコードが計算します。MIT Parley経由のClaudeは、渡した結果を根拠の参照付きで説明します。回答が検査を通らなければ定型文を表示します。

**画面：** HTML/CSS→Python WSGI→データ層とSQLite、読み込んだ時刻表・入力→エンジン→構造化した結果、別の枝に計算済みデータ→MIT Parley→検査→説明または定型文。開発ツールCodex/Claude Code、テストpytestを小さく表示します。記録したモデルはclaude-opus-5-5ですが、.envは映しません。

### 0:45–1:25 住民の実演

> 12月3日10時の病院の予約を確認します。用事は1時間、帰宅期限は13時です。入力を確認して計算します。バスは9時15分に着き、11時57分に帰宅できます。大人の現金運賃は合計600円、公開されている1日券は500円です。説明を求め、この外出を本人用に保存できます。この住民アカウントで担当者の画面を直接開くと拒否されます。

**画面：** resident-aで入力済みのフォームから確認→計算、到着・用事・帰宅・運賃を拡大。保存前にAIへ質問し根拠欄を見せ、保存して開き直します。住民のまま/plannerを直接開いたForbiddenを短く見せます。

### 1:25–2:10 担当者の実演

> 担当者は16件の参照外出から始めます。11時35分の北部シャトルを削ると、それまで成立した2件が帰宅期限を満たせなくなります。平日18時05分の便を土曜に追加すると1件が改善します。不変と未解決も表示します。各シナリオは時刻表のコピーを変更し、元の外出入力を固定するため、利益と不利益の両方を確認できます。理由を質問し、入力とデータ版を含む比較結果をダウンロードできます。

**画面：** 担当者へ切替。基準は成立8・不成立7・判定不能1。削減は改善0・悪化2・不変13・未解決1（悪化hc-001、tc-001）。土曜追加は1/0/14/1（改善hc-002）。短くAI説明を見せ、実際のJSONを開きcomparison.counts、inputs、feed.feed_version、baseline_idを表示します。

### 2:10–2:30 架空の集計

> 別の画面で、架空の外出判定120件を集計します。これは実演用の判定で、住民数や実測需要ではありません。5件未満の群を隠し、本人用に保存した外出はこの生成済みの例を更新しません。

**画面：** 地域別の表示120・非表示0から3軸の表示0・非表示66へ。「架空の判定、人数ではない」「5件未満は非表示」を表示します。

### 2:30–3:00 コードと根拠

> コードのcheck_outingが行き、用事、帰宅期限を結び付けます。説明層は、AI回答を表示する前に引用先と一部の事実を検査します。人が確認した21件は、未見の5件を含め、記録した期待値の項目と一致しました。別の自動テストで判定、権限、定型文への切替を確認しています。これらは実演した範囲を支える検査です。

**画面：** journey.pyの327〜341行を8秒、_askの195〜204行を8秒、人による確認記録を7秒、実際のpytest結果を7秒。人の21件（開発16＋未見5）とソフトウェアテスト数を分けて表示します。

### 3:00–3:30 限界と締め

> 対象は選択したバス路線、1か所の目的地、片道最大1回の乗り換えです。自宅側と目的地側の徒歩時間は入力値、乗換徒歩は推定です。結果は時刻表の有効期間に依存し、最初の失敗理由だけを表示します。AIの検査は全文章の正しさを証明しません。これは公開時刻表に照らした確認であり、実際の移動の保証ではありません。

**画面：** 対象路線と有効日、目的地1か所・片道乗換1回、入力／推定の徒歩、最初の失敗理由、AIの限界を1枚に。アプリとリポジトリのリンクで締めます。

## 録画の準備

既存のサーバーと監査済み16件の基準を使い、録画中はデータ版・入力・基準を変えません。実際の操作の間を編集で短縮し、ログイン、全項目の入力、AI待ちを長く映しません。返ってきた回答の「AI explanation」または「Fixed explanation」を残し、定型文を実AIの回答として扱いません。録画前に`secrets/demo-accounts.txt`、`.env`、認証情報の設定画面を閉じます。

住民の入力はtc-006です。日本時間の2026-12-03、松井田四つ角→碓氷病院前、出発可能08:30、予約10:00、用事60分、帰宅期限13:00、両端徒歩0分、乗換0回、予算は空欄。行き09:03–09:15、用事10:00–11:00、帰り11:46–11:57です。徒歩0分は入力前提で、実際の徒歩不要を証明しません。1日券500円は保存した公式運賃案内に基づきます。

保存前の計算結果で **“Can I attend my appointment and be home in time, and what would it cost?”** と質問します。保存済み画面には質問欄がありません。担当者の削減シナリオには **“Which outings became worse, and why?”** を使います。地域のAI説明を追加で映すならBaselineのInclude grouped fictional checksでareaを選びます。集計画面自体には質問欄がなく、全AI機能や全出力を本編に収める必要はありません。

コードは上の英語表のファイル・関数・行を使い、大きく読みやすくします。主な2箇所はjourney.pyの327〜341行とexplain/__init__.pyの195〜204行です。固定入力の比較を重視する場合は後者をworkflows.pyの26〜40行に置き換えられます。scenarios.pyの72〜89行は時刻表コピーの補助です。全部を短時間に切り替えません。

## 検証の表示と主張の範囲

- 人による21件（開発16＋未見5）は記録した期待値の項目に一致した検証です。あらゆる外出の正しさの証明ではありません。
- READMEには11/27の全322件通過・スキップなしと、その後の指示文変更に対する説明・評価73件通過があります。重複した実行なので合計しません。実際に保存したターミナル結果か、録画前にREADMEのコマンドを実行した結果を映し、過去の記録を新規実行と偽りません。
- AI評価を映すなら過去20問は正しい19・不足1・捏造0・誤り0のままです。定型文の修正は別の回帰確認とAlexの承認で、過去の結果を20/20に変えません。詳しい内訳はリポジトリに残して本編では省略できます。
- `/planner`の拒否はUIの1境界です。APIや所有者の検査は別のテストで、AIの操作ツールはありません。
- 代理利用者3人と独立再現は、READMEに実際の結果が記録されるまでは成功と言いません。録画前に終われば検証の1文を正確な結果に差し替えて計時します。
- サーバーはPython WSGIでありFastAPIではありません。AIには構造化した計算済みの根拠を渡し、RAGやベクトル検索の実装とは説明しません。シナリオは定義済み2件で、自動最適化ではありません。集計は架空の判定で、実測需要や私的な保存のライブ集計ではありません。

長ければ2件目のAI説明、JSONの長いスクロール、追加のコード、長い題名を削ります。住民の結果、両シナリオ、テスト数の区別、重要な限界を残します。

## 決定ログ

### 2026-11-27 18:23:08.790 — 最終動画の構成を作成

- **問い：** 教授の約3分半の最終課題に合う原稿と動作画面は何か。
- **検討：** 長く将来計画も含む中間の原稿と、完成した結果に絞る実演。読みやすいコードと素早すぎる切替。記録した検証と未実施の人による確認。
- **手順：** 英語403語と3分30秒の編集目安を用い、2シナリオの影響を中心に住民・根拠・限界を具体的に示します。日本語訳を併記します。既存範囲での録画手順で、新しい設計判断ではありません。
- **本文変更：** 中間の提出記録を残して別の最終ガイドを作り、READMEとプロンプトログから参照します。完了状況はREADMEに記録します。
