# Plan

When we build what, and who does what. What we build is in [build-brief.md](build-brief.md). This plan changes as
we go. Hours are estimates. English first, Japanese below. If the two differ, fix both.

The overall order is: class midpoint (Nov 19), class final (Dec 3), ODPT submission (Jan 11, 09:59 Boston time).
We do most of the work together in the meetings. Meetings end by 18:00. Dec 11 is off.

## Until the class final (Dec 3)

| When                                    | What we do together                                                                                                                                                                                                                               | Requirements                                                                | Taka's homework                                | Alex's homework                                                                        |
| --------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------- | ---------------------------------------------- | -------------------------------------------------------------------------------------- |
| **Nov 13, 15:30–17:00**          | Check one outing by hand; result format; route data import; outward journey check                                                                                                                                                                 | R5 (first case), R2 (input format), R4 (format), **R1**, R3 (outward) | None                                           | None                                                                                   |
| **Nov 18, 16:00–17:30**          | Run one outing end to end on the real data (outward, activity, return) and show it as command output; compare with the hand-checked results; video script and what the Code and Demo parts show; decide the R3 approval points the midpoint needs | **R3**, R5, R7                                                        | None                                           | Record and submit the midpoint video, 1h                                               |
| **Nov 19**                        | **Class midpoint**: submit the repository link and a video of about 4 minutes (Alex submits)                                                                                                                                                | R1, R4; R2, R3 (first version); R5, R7 (in part)                            | —                                             | —                                                                                     |
| **Nov 20, 3h (start to confirm)** | Midpoint feedback; remaining R3 approval points; all five outings; result card; test outing set                                                                                                                                                   | **R5**, R4, R7                                                        | None                                           | Continue the screens, 3h                                                               |
| **Nov 27, 10:00–12:00**          | Scenario comparison; screens; user test preparation                                                                                                                                                                                               | **R6**, R2 (input screen), R4, R7                                     | Fixes, 2h; help with user tests, 1h (optional) | User tests, 1.5h; README (install, run, understand the project), 1h; final video, 1.5h |
| **Dec 3**                         | **Class final**: submit the working implementation, the repository with its README, and a video of about 3.5 minutes (Alex submits)                                                                                                         | R1–R7 (R8 to decide)                                                       | —                                             | —                                                                                     |
| **Subtotal**                      | **8h**                                                                                                                                                                                                                                      |                                                                             | **3h**                                   | **8h**                                                                           |

The Requirements column lists the requirements each meeting works on. **Bold** means the meeting finishes that
requirement.

**R8** (plain-language explanation) has no meeting yet. Either add about 30 minutes on Nov 27, or treat it as a
stretch goal for the class version. If Nov 27 runs short, give R6 priority over the screens: comparing journeys
helped and harmed is the strength the professors pointed out.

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

**What we show:**

- Working repository with the route data import and a simple way to run the app
- Journey engine running on real timetable data: one or two outings checked from outward journey to return journey
- A result with its reason: works by the timetable, no suitable journey, or unable to determine
- A comparison with hand-checked results for those outings
- A simple display: command output or a basic page, not the final screens
- A plan for the rest: what we learned about the data, the remaining risks, and the work through to the final

**Not ready yet:** all five outings checked and the test outing set (Nov 20), result card and final screens
(Nov 20–27), scenario comparison (Nov 27), AI explanation (only if time allows), on-demand journeys (ODPT version).

**Main risk:** we only have two 90-minute meetings before the midpoint. If we fall behind, one outing running end to
end is still a useful demo, and we can explain any problems we found in the data.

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

- The submission times on Nov 19 and Dec 3 (the dates are confirmed).
- The link to the professor's video templates (Alex).
- How to give the professor access to the private repository.
- The start time for 3-hour meetings, which must end by 18:00.
- Whether we can both meet on Dec 25 and Jan 1.
- ODPT build time will probably be tight. On Dec 4, we can decide whether to add work sessions or narrow the scope.
- Whether the repository must be public for the class. At the end, we publish a clean copy rather than making this
  one public, because removed files stay in the git history.

## Decision log

Newest first. Old entries are not rewritten.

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

## 授業の最終（12/3）まで

| いつ                                    | 2人でやること                                                                                                                                                                             | 要件                                                            | Taka の宿題                              | Alex の宿題                                                                |
| --------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | --------------------------------------------------------------- | ---------------------------------------- | -------------------------------------------------------------------------- |
| **11/13 15:30〜17:00**            | 1件を手で確認、判定結果の形、路線の読み込み、行きの判定                                                                                                                                   | R5（1件目）、R2（入力の形）、R4（形）、**R1**、R3（行き） | なし                                     | なし                                                                       |
| **11/18 16:00〜17:30**            | 本物のデータで1件を通しで動かし（行き・用事・帰り）、コマンドの出力で見せる。手で確認した結果との照合。動画の台本と、Code・Demo で映すもの。R3 の承認ポイントのうち中間に要るものを決める | **R3**、R5、R7                                            | なし                                     | 中間の動画の録画と提出 1h                                                  |
| **11/19**                         | **授業の中間**：リポジトリのリンクと約4分の動画を提出（Alex が提出）                                                                                                                | R1、R4。R2・R3（最初の版）。R5・R7（一部）                      | —                                       | —                                                                         |
| **11/20、3h（開始時刻は要確認）** | 中間の指摘の反映、R3 の残りの承認ポイント、5件の照合、結果カード、テスト用の外出セット                                                                                                    | **R5**、R4、R7                                            | なし                                     | 画面の続き 3h                                                              |
| **11/27 10:00〜12:00**            | シナリオ比較、画面、ユーザーテストの準備                                                                                                                                                  | **R6**、R2（入力画面）、R4、R7                            | 修正 2h、ユーザーテストの協力 1h（任意） | ユーザーテスト 1.5h、README（install・run・中身の説明）1h、最終の動画 1.5h |
| **12/3**                          | **授業の最終**：動く実装、README つきのリポジトリ、約3.5分の動画を提出（Alex が提出）                                                                                               | R1〜R7（R8 は未定）                                             | —                                       | —                                                                         |
| **小計**                          | **8h**                                                                                                                                                                              |                                                                 | **3h**                             | **8h**                                                               |

要件の欄は、その回に扱う要件。**太字**は、その回で完了させる要件。

**R8**（平易な説明）を入れる定例がまだありません。11/27 に30分ほど足すか、授業版では余裕があれば扱いにするか。
11/27 の時間が足りなければ、画面より R6 を優先します。助かる移動と困る移動の比較は、教授が強みと言った点です。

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

**見せるもの：**

- 路線データを読み込め、簡単に動かせるレポジトリ
- 実際の時刻表で動く判定エンジン（1〜2件を行きから帰りまで判定）
- 理由つきの結果（時刻表の上で行ける／行ける便がない／判定できない）
- それらの外出と、手で確認した結果の比較
- 簡単な表示（コマンドの出力か基本的なページ。最終の画面ではない）
- 残りの計画（データについて分かったこと、残るリスク、最終までの作業）

**まだ見せないもの：** 5件すべての照合とテスト用の外出セット（11/20）、結果カードと最終の画面（11/20〜27）、
シナリオ比較（11/27）、AI の説明（余裕があれば）、オンデマンド（ODPT 版）。

**主なリスク：** 中間の前の定例は90分の2回だけです。遅れた場合も、1件を通しで動かせれば実演として意味があり、
データで見つかった問題も説明できます。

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

- 11/19 と 12/3 の提出の時刻（日付は確定）。
- 先生の動画テンプレートのリンク（Alex）。
- 非公開のリポジトリを先生に見せる方法。
- 3時間の定例の開始時刻（18時までに終える必要がある）。
- 12/25 と 1/1 に2人とも集まれるか。
- ODPT 版は時間が足りない可能性が高い。12/4 に、作業枠を足すか範囲を絞るかを決める。
- 授業でレポジトリの公開が必要か。最後は、このレポジトリを公開にせず、きれいな写しを公開する
  （消したファイルも git の履歴に残るため）。

## 経緯

新しい順。過去の項目は書き換えない。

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
