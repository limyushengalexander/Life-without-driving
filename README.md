# Life Without Driving

Life Without Driving lets residents who cannot drive check in advance whether they can get to a hospital or a shop
by bus and back home, and lets the city's transport planner check, before changing a timetable, whose outings the
change would break. It is built for Annaka, Gunma, Japan.

[Watch or download the final project video (MP4, 3:29)](1.125%20Project%20Final%20Video.mp4) · English first, followed by Japanese.

## Background

The 2015 Gunma person-trip survey reported that 78% of trips in Annaka were by car and 0.1% by bus. Annaka City's
transport plan also reports about 30% of residents outside the public transport catchment. These are historical
context figures, not a measurement of today's demand. Japan's transport ministry (MLIT) addresses transport gaps in its 2026
policy. People who cannot drive, many of them older, depend on the city's buses. On a weekday, each route runs 9 to
30 trips, both directions combined.

## The problem

**Residents cannot check in advance whether a whole outing works.** A hospital visit or a shopping trip works only
if the bus there, the appointment and a bus back all line up. With few buses, the trip back depends on when the
appointment ends. In a shared-taxi survey in Daisen City, users said that when the hospital is busy they miss the
11:00 ride and wait until 12:00. A route search answers one trip at a time, so it cannot tell you in one step
whether you will make the appointment and get home afterwards.

**The city cannot check, before changing a timetable, whose outings it will break.** Demographics do not show who
cannot get where. The city asks residents where they cannot go only once per plan. In Gotsu City, a return bus was
moved from 14:00 to 13:00; the harm came to light only when residents spoke up, and the bus was moved back.

## What the prototype does

Residents and the planner use the same calculation and see outings on the same evidence.

- **Residents:** enter an appointment time, when to be home and an optional outing purpose, and check whether the
  day's outing works by the published timetable and what it costs. If it does not work, the app shows the first
  condition that fails. Residents can separately share a coarse summary for planner aggregation.
- **Planner, before a timetable change:** apply a proposed change to 16 typical outings checked by hand, and compare
  which get better and which get worse.
- **Planner, where outings fail:** group checks that residents explicitly shared, by origin area, departure time
  band or purpose. A separate source selector retains the 120 generated sample checks. These sources and the
  16 reference outings have separate counts; official city figures are separate historical context.
- **Planner, finding options:** compare a limited set of timetable changes, ranked by their calculated effects on
  the reference outings. AI can explain an evaluated option; it cannot create or apply changes.

The interface calls the fixed comparison set **Reference outings** and generated records **sample checks**.
A small **Sample data** label sits beside generated statistics. These neutral labels keep the tasks clear;
the checks remain generated examples, with their origin retained in source details and downloaded evidence.
AI explanations use the same terms and answer questions about data origin honestly. **Resident-shared checks**
come from the explicit reporting action in this local app; they are not a count of people or measured city demand.

## Run it

You need Python 3.9 or later. Run these commands from the repository root.
For the exact class results, first place the retained `feed.zip` and its `manifest.json` in `data/raw/annaka/`.
Check the manifest’s SHA-256 against the fingerprint under [Data](#data), then add `--from-disk` to the
`scripts/fetch_gtfs.py` command below. Running that command without the flag downloads the current feed.

**Windows (PowerShell)**

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install --upgrade pip
.\.venv\Scripts\python.exe -m pip install -e . pytest
.\.venv\Scripts\python.exe scripts/fetch_gtfs.py
.\.venv\Scripts\python.exe scripts/setup_demo.py
.\.venv\Scripts\python.exe scripts/prepare_demo.py --db data/lwd.sqlite --store data/app.sqlite
.\.venv\Scripts\python.exe scripts/serve.py --romaji --store data/app.sqlite
```

**macOS / Linux**

```bash
python3 -m venv .venv
.venv/bin/python -m pip install --upgrade pip
.venv/bin/python -m pip install -e . pytest
.venv/bin/python scripts/fetch_gtfs.py
.venv/bin/python scripts/setup_demo.py
.venv/bin/python scripts/prepare_demo.py --db data/lwd.sqlite --store data/app.sqlite
.venv/bin/python scripts/serve.py --romaji --store data/app.sqlite
```

Open **http://localhost:8000/** and stop the server with **Ctrl+C**.

To reopen an already prepared demo, run only the final `scripts/serve.py` command for your operating system.
Keep that terminal running while using the app. If localhost refuses the connection, start the server again;
you do not need to repeat installation, account setup or data preparation.

- **Sign in** as `resident-a`, `resident-b` or `planner`. `setup_demo.py` writes their passwords only to
  `secrets/demo-accounts.txt` (ignored by Git). Run it once; it will not overwrite existing accounts.
- **Tests.** Open another terminal in the repository root. Run `.\.venv\Scripts\python.exe -m pytest -q` on Windows
  or `.venv/bin/python -m pytest -q` on macOS or Linux.
- `--romaji` adds Roman-letter readings alongside Japanese names where the source provides supported readings.
  The same labels are used across resident and planner choices, saved outings, comparisons and explanations.
  Group-label readings are derived from named GTFS stops, not official English district names. These are readings,
  not translations; original names and downloaded evidence remain unchanged. Street-map tile text is unchanged.
- **Map:** public GTFS routes and stops overlay OpenStreetMap streets in one pan-and-zoom view. Street tiles need
  internet access; routes and stops remain if tiles fail. A local SVG fallback works without JavaScript, and
  timetable calculations do not need the street-map service.

**AI explanation (optional).** It uses the MIT Parley API. Without it, every result still shows its fixed reason.
To enable it, run `.\.venv\Scripts\python.exe -m pip install -e ".[ai]"` on Windows or
`.venv/bin/python -m pip install -e ".[ai]"` on macOS or Linux. Put the following three settings in `.env` at the
repository root, then restart the server. Keep the key private. Git ignores this file.

```
LWD_AI_API_KEY=<your Parley key>
LWD_AI_BASE_URL=https://parley.api.mit.edu
LWD_AI_MODEL=claude-opus-5-5
```

## Try it

The expected figures are for the data snapshot in [Data](#data).

**1. Check one outing (resident).** Sign in as `resident-a` and enter a hospital visit:

| Field | Enter |
|---|---|
| Start stop → Destination stop | 松井田四つ角 → 碓氷病院前 |
| Outing date | 2026-12-03 |
| Leave home after / Be home by | 08:30 / 13:00 |
| Appointment time / Time at the destination | 10:00 / 60 minutes |
| Walking, both ends | 0 minutes |
| Transfers each way | Direct buses only |

You can also set a round-trip budget. Choose **Review this outing**, then **Confirm & calculate**. Expected: **works
by the published timetable**, arriving 09:15, home at 11:57, ¥600 in cash or ¥500 with the one-day pass. The result
lists each bus, the assumptions and the timetable version. You can save the outing (only this account sees it) or
ask the AI about the result.

**Outing purpose** offers Hospital visit, Shopping, Office / errands, Leisure, Other and Prefer not to say.
Purpose stays with your confirmed inputs and saved outing; it does not change the journey calculation.
On the result, **Share with planner** is separate from saving. Review the coarse summary before sharing:
origin area, purpose, earliest-departure time band and calculated outcome. The planner receives grouped counts,
not your account, exact stops, outing date or complete journey. Stops outside the configured area mapping are
shown as unassigned rather than guessed. Repeating the same submission from the same account does not add
another check. A private save alone never shares anything, and no report is sent to the city.

To check the same outing one day later, click **Check next day — 2026-12-04** on this result. The button shows
the day after your selected outing date and confirms that exact date when clicked. All other conditions stay
the same. This calculates a new result without asking AI or saving it; choose **Save to my outings** separately
if you want to keep it. A date outside the timetable's coverage returns "unable to determine".

Every result is one of three: "works by the published timetable", "no suitable journey" with the first condition
that fails, or "unable to determine" (for example, a date the data do not cover; missing data is never read as "no
bus"). To see "no suitable journey", change the date to a Sunday ("No bus runs on 2026-12-06") or "Be home by" to
11:30 (the bus back gets home too late).

**2. Open Analytics (planner).** Sign in as `planner` and open `/planner`. The 16 reference outings, such as 9:00 and 10:00 hospital
appointments and morning trips to a shopping mall from different districts, have a summary and an expandable table: 8 work,
7 have no suitable journey, 1 is unable to determine. Open any outing to see why. **Routes and stops** combines
published GTFS routes and neutral stop markers with OpenStreetMap streets in one map. Pan and zoom the layers
together; **Reset map view** restores the initial extent. This is geographical context, not a selected journey or a verified walking route.
Below the reference outings, **Area patterns** defaults to resident-shared checks; use the source selector for
the generated sample checks. Official 2020 Census figures appear in the Annaka context section at the bottom,
after explanations and evidence/source details. These datasets have different meanings and are not added together. Action buttons use a consistent green style, including
downloads, sign-out and map zoom controls.

**3. Test a timetable change (planner).** Open `/planner/scenarios`, choose a change and compare. Both changes are
fictional examples, not city proposals.

- *Cut the 11:35 North Shuttle (KS) trip:* 2 outings get worse (hc-001 and tc-001), 13 are unchanged, 1 is unresolved.
- *Run the weekday-only 18:05 KS trip on Saturdays too:* 1 outing gets better (hc-002), 14 are unchanged, 1 is unresolved.

Under **Try your own timetable change**, choose one published trip and remove it, shift every stop time by up to
60 minutes earlier or later, or add a copy on one day group: weekdays, Saturdays or Sundays. Shifts must stay within
00:00–23:59. An added copy keeps the original times, stops and fares and runs only on dates with existing service,
within the feed's validity; it cannot create service on a no-service Sunday or holiday. Comparisons use temporary
timetable copies with the same outing conditions and leave the stored baseline unchanged.

**4. Explore Area patterns (planner).** Choose **Resident-shared checks** or **Sample checks**, then group by
origin area, purpose or earliest-departure time band. `/planner/groups` also opens this view directly. Shared
counts update after residents explicitly report their calculated results and the planner reloads the view.
Both sources hide groups smaller than five; one new report may therefore leave the visible table empty.
Totals and downloads include shown groups only. Choose a broader grouping when needed. The sample source
contains 120 generated checks and is never combined with submissions. Timetable changes still use the fixed
16 reference outings; sharing a check does not add it to those comparisons.

**5. Find timetable options (planner).** Open `/planner/options`, choose one published trip and a maximum shift
from 0 to 30 minutes. **Compare options** evaluates the two prepared changes plus earlier/later shifts of that
trip in five-minute steps, up to the selected limit. Invalid same-day shifts are omitted. Code ranks the results
by most improved outings, then fewest worsened; exact ties use the scenario ID. Unresolved results remain visible
and do not count as benefits. **Explain ranked options** optionally asks AI to explain only the highest-ranked
candidate's calculation. It does not ask AI to choose changes or alter the timetable.

Baseline, grouped-check, scenario and option-comparison evidence can be downloaded as indented JSON. Optional AI
explanations describe calculated evidence. If AI is unavailable or its answer fails the checks, a labelled fixed
explanation remains available; this is not a failed timetable calculation.

## What it can and cannot claim

- **How results are made:** code does every calculation; the AI only explains results that code has already
  calculated. Code checks cited fields and selected facts; these checks do not verify every claim in the text.
- **Journey checks.** The engine matched the manually recorded expectations for all **21 outings** (16 development
  cases and 5 held out). Reviewers used the city’s PDF timetables for scheduled journeys and GTFS validity dates for
  the two held-out date-boundary cases. The expected results for the held-out set were recorded before its first engine run.
- **AI explanations.** The human review graded 20 of 20 answers correct, with zero invented, missing or wrong answers.
  It includes 19 recorded answers and one rechecked after an instruction correction. [Grading record](evals/results/r8-final-human-review-20261129.json)
- **Usability and reproduction.** Three testers completed the core tasks. A student outside the build team used the README
  and retained timetable to reproduce the 16-outing baseline and both scenario results.
- **Software tests.** All 476 automated tests passed in the December 3, 2026 run.
- **Not claimed:** that a bus will actually run. Results follow the published timetable for one data snapshot, with
  no delays or cancellations.
- **Option ranking:** the search compares a limited set, not every possible timetable. A high rank does not
  establish an optimal schedule, available drivers or vehicles, feasible operating costs, or benefits to real residents.
- **City context:** the population and commuting counts are from the 2020 Census and cover all Annaka City.
  Commuting figures include all transport modes. These are not current passenger flows, bus demand or weights
  for the fictional checks.
- **Out of scope:** rail, taxis, the on-demand Anna-car and the two An-bus lines missing from the data. "No suitable
  journey" does not mean no car-free trip exists. Users supply walking times at the two ends. Transfer walking is
  estimated from stop coordinates. The engine allows up to one transfer in each direction.
- **Demo only:** the app runs on your own computer, uses fictional accounts and outings, and never books transport.
- **Known weakness:** the AI explanation is often wordy and over-cautious.

## How it works

```text
GTFS feed + manifest → data layer (SQLite) → daily timetable → journey engine ← outing (inputs)
                                                                   ↓
                         resident result / saved outing      planner baseline → map, table, scenarios
                                                                   ↓
                                                   AI explanation (optional, checked by code)
```

- One engine serves the resident screen, the planner pages and the command line. Only the data layer touches storage.
- The AI gets the calculated result and returns text only; it has no tools.
- Locally served Leaflet draws GTFS routes and stops over OpenStreetMap street tiles in one map. The layers share
  a geographical projection and pan/zoom. Tile requests describe the viewed public map area, not private outings.
  If tiles fail, the vectors remain; without JavaScript, a local SVG shows the published coordinates.
- The server checks role and ownership on every request.

## Data

- **Timetable:** [Annaka City route bus GTFS](https://api.gtfs-data.jp/v2/organizations/annakacity/feeds/annakashi-rosenbus/files/feed.zip),
  published by Annaka City through the GTFS Data Repository, **CC BY 4.0**. Downloaded data are not committed.
- **Snapshot behind every result here:** version `2026/03/02改正-見える化ver2.6e`, 85,000 bytes, SHA256
  `9977c46c8d03c473f584535df103977f6c2ee25daa6abfe84307a45eb6b171a5`.
- **Valid period:** the data declare May 15, 2026 – March 31, 2027. The city's PDF timetables say "as of June 1,
  2026" and give no end date.
- **Hand checks:** the city's PDF timetables for the
  [KS](https://www.city.annaka.lg.jp/uploaded/attachment/21618.pdf),
  [LL](https://www.city.annaka.lg.jp/uploaded/attachment/21625.pdf) and MS
  ([to Annaka Station](https://www.city.annaka.lg.jp/uploaded/attachment/21627.pdf),
  [to Matsuida](https://www.city.annaka.lg.jp/uploaded/attachment/21628.pdf)) routes, dated June 1, 2026.
- **Fares:** the data's fare tables (¥300 per boarding); the ¥500 one-day pass from the city's
  [transport guide](https://www.city.annaka.lg.jp/page/2441.html), in `data/fare_passes.json`.
- **Official city context:** `data/context/annaka.json` records four **2020 Census** counts: 54,907 residents;
  19,753 aged 65 or older; 12,047 residents working or studying outside Annaka; and 8,831 people living elsewhere
  who work or study in Annaka. Population figures come from the city's
  [Fourth Gender Equality Plan, printed p. 5](https://www.city.annaka.lg.jp/uploaded/attachment/10798.pdf#page=10);
  commuting figures come from its
  [Urban Planning Master Plan, printed p. 11](https://www.city.annaka.lg.jp/uploaded/attachment/17073.pdf#page=11).
  The commuting figures count people across transport modes, not daily trips or bus riders. The project supplies English labels
  and a small numeric summary; it does not redistribute those PDFs or claim their contents are CC BY.
  See [Annaka City's copyright notice](https://www.city.annaka.lg.jp/site/userguide/6997.html).
- **Background figures:** [Annaka City public transport plan, FY2026–2030 (summary)](https://www.city.annaka.lg.jp/uploaded/attachment/20228.pdf),
  citing the 2015 Gunma person-trip survey; [MLIT transport-gap policy (2026)](https://www.mlit.go.jp/sogoseisaku/transport/content/002005747.pdf);
  [Daisen City shared-taxi survey](https://www.city.daisen.lg.jp/uploads/contents/archive_0000001524_00/03_H30_noriai.pdf);
  Gotsu City case from a Ministry of Internal Affairs and Communications survey (2022).

## Outside material

- Runtime: Python standard library and SQLite. Development: pytest, Hatchling.
- Optional AI: MIT Parley (Claude models on Amazon Bedrock) through the [Anthropic Python SDK](https://github.com/anthropics/anthropic-sdk-python).
- Map library: [Leaflet 1.9.4](https://leafletjs.com/reference-1.9.4.html), with JavaScript and CSS served locally
  from the [versioned source](https://github.com/Leaflet/Leaflet/tree/v1.9.4) and its BSD 2-Clause licence retained.
  No CDN is needed for the map library.
- Street tiles: © [OpenStreetMap contributors](https://www.openstreetmap.org/copyright), with visible attribution.
  Internet access is required for the street layer. Tiles load as the map is viewed, with ordinary browser caching
  and no bulk download or offline prefetch, following the [tile usage policy](https://operations.osmfoundation.org/policies/tiles/).
- AI coding assistants (Claude Code and Codex) were used during development.

---

# Life Without Driving（日本語）

Life Without Driving は、運転できない住民が、バスで通院や買い物に行って帰ってこられるかを前もって確かめ、市の交通担当者が、
時刻表を変える前にどの住民の外出が成り立たなくなるかを確かめるためのウェブアプリです。舞台は群馬県安中市です。

[最終発表の動画を見る・ダウンロードする（MP4、3分29秒）](1.125%20Project%20Final%20Video.mp4)

## 背景

2015年の群馬県パーソントリップ調査では、安中市の移動の78%が車、0.1%がバスでした。安中市地域公共交通計画では、
住民の約30%が公共交通の圏外に住むとされています。これらは過去の背景データで、現在の需要を測った数字ではありません。
こうした交通空白の解消は、国土交通省も2026年の方針で取り上げています。運転できない人の多くは高齢者で、市のバスに頼っています。
平日の便数は、路線あたり両方向あわせて9〜30本です。

## 課題

**住民は、外出全体が成り立つかを前もって確かめられません。** 通院や買い物は、行きの便、用事、帰りの便がそろって初めて
成り立ちます。便が少ないと、帰りは用事が終わる時刻しだいです。大仙市の乗合タクシーの調査では、病院が混むと11時の便を逃し、
12時まで待つという声がありました。乗り換え検索は片道ずつしか答えないため、「予約に間に合い、用事の後に帰れるか」を一度に
確かめられません。

**市は、時刻表を変える前に、誰の外出が成り立たなくなるかを確かめられません。** 人口統計では、誰がどこへ行けずに困っているかは
わかりません。住民に行けない場所を聞くアンケートは、計画ごとに1回です。江津市では帰りの便を14時から13時に移し、住民の声で
初めて不利益がわかって、元に戻しました。

## この試作でできること

住民と担当者が同じ計算を使い、同じ根拠で外出を見られるようにします。

- **住民：** 予約の時刻、帰宅の締切、任意の外出目的を入れ、その日の外出が時刻表の上で成り立つか、運賃はいくらかを確かめます。
  成り立たないときは最初の条件を示します。別の明示操作で、担当者の集計用に粗い要約を共有できます。
- **担当者（改正の事前比較）：** 時刻表の変更案を、手で検証した典型的な外出16件に当て、どれが良くなり、どれが悪くなるかを比べます。
- **担当者（成り立たない場所の把握）：** 住民が明示的に共有した判定を、出発地域・出発時間帯・目的で集計します。
  別のデータ選択で、生成したサンプル120件も表示できます。これらと参照外出16件は別々に数え、市の公式統計も過去の背景として区別します。
- **担当者（変更候補の比較）：** 限られた時刻表変更の候補を比べ、参照の外出への計算結果で順位をつけます。AI は計算済みの
  候補を説明できますが、変更を作ったり適用したりはできません。

画面では固定した比較用の集合を **Reference outings**、生成した記録を **sample checks** と呼び、生成した統計のそばに
小さく **Sample data** と表示します。操作をわかりやすくする中立的な表現ですが、確認の記録は生成した例のままで、
出典の詳細とダウンロードする根拠に由来を残します。AI の説明も同じ言葉を使い、データの由来を聞かれたら事実どおり答えます。
**Resident-shared checks** はこのローカルアプリで明示的に共有した判定で、人数や市の実測需要ではありません。

## 動かし方

Python 3.9 以上が必要です。リポジトリの一番上のフォルダで、英語版「Run it」のコマンドを実行します（Windows は PowerShell、
macOS / Linux は bash）。

**http://localhost:8000/** を開きます。止めるときは **Ctrl+C** です。`resident-a`、`resident-b`、`planner` のどれかで
サインインします。パスワードは、`setup_demo.py` が `secrets/demo-accounts.txt`（Git には入りません）にだけ書きます。

準備済みのデモを再び開くときは、使うOSの最後の`scripts/serve.py`のコマンドだけを実行します。
アプリを使う間はそのターミナルを動かしたままにします。localhostが接続を拒否したらサーバーを再起動します。
インストール、アカウント作成、データ準備を繰り返す必要はありません。

授業の結果を再現するには、上のコマンドを実行する前に、保存した `feed.zip` と `manifest.json` を `data/raw/annaka/` に置きます。
マニフェストの SHA-256 を[データと出典](#データと出典)の値と照合し、英語版の手順の `scripts/fetch_gtfs.py` に `--from-disk` を付けてください。
この指定を省くと最新データをダウンロードします。

テストは別のターミナルで、Windows では `.\.venv\Scripts\python.exe -m pytest -q`、macOS / Linux では `.venv/bin/python -m pytest -q` を実行します。
任意の AI 説明を使う場合は、[英語版の手順](#run-it)にある OS 別コマンドで追加パッケージを入れます。
リポジトリ直下の `.env` に `LWD_AI_API_KEY`、`LWD_AI_BASE_URL`、`LWD_AI_MODEL` を設定し、サーバーを再起動します。鍵は共有しないでください。
AI を使えない場合も定型の説明が表示されます。

`--romaji` は、出典に対応する読みがある日本語名にローマ字を併記します。住民・担当者の選択肢、保存した外出、変更比較、説明で
同じ表示を使います。集計の地名の読みは特定の GTFS 停留所から作るもので、地区の公式英語名ではありません。英訳ではなく読みであり、
元の名前やダウンロードする根拠は変えません。街路地図のタイル内の文字も変えません。

公開 GTFS の路線と停留所を OpenStreetMap の街路に重ね、1つの地図で移動・拡大できます。街路タイルにはネット接続が必要ですが、
タイルを読めなくても路線と停留所は残ります。JavaScript が使えない場合はローカルの SVG を表示し、時刻表の計算も街路地図に依存しません。

## 使ってみる

期待値は[データと出典](#データと出典)の写しでのものです。

**1. 外出を1件確かめる（住民）。** `resident-a` でサインインし、通院の例を入れます。

| 項目 | 入れるもの |
|---|---|
| 出発のバス停 → 目的地のバス停 | 松井田四つ角 → 碓氷病院前 |
| 日付 | 2026-12-03 |
| 家を出られる時刻／帰宅の締切 | 08:30／13:00 |
| 予約の時刻／目的地での時間 | 10:00／60分 |
| 徒歩（両端） | 0分 |
| 乗り換え | 直通のみ |

往復の予算も入れられます。**Review this outing** で内容を確かめ、**Confirm & calculate** で計算します。期待値は
**時刻表の上では成り立つ**で、09:15に着き、11:57に帰宅します。運賃は現金600円、または1日券500円です。使う便、仮定、
時刻表の版も表示されます。外出は保存でき（このアカウントだけが見られます）、結果について AI に質問もできます。

**Outing purpose** では通院、買い物、用事、余暇、その他、回答しないから選べます。目的は確認済み入力と保存する外出に残り、
旅程計算は変えません。結果の **Share with planner** は保存と別の操作です。出発地域、目的、出発の下限の時間帯、計算結果という
粗い要約を確認して共有します。担当者には集計だけを見せ、アカウント、正確な停留所、外出日、旅程全体は渡しません。
地域対応がない停留所は推測せず未割当とします。同じアカウントから同じ内容を繰り返し共有しても件数は増えません。
個人用の保存だけでは共有されず、市に報告を送る操作でもありません。

同じ条件で翌日を確かめるには、この結果の **Check next day — 2026-12-04** を押します。ボタンには選んだ外出日の翌日が
表示され、押すとその日付を確認したうえで計算します。他の条件はすべて引き継ぎます。AIへの問い合わせや自動保存はしません。
残したい場合は、別に **Save to my outings** を選びます。時刻表の有効期間外の日付は「判断できない」となります。

結果は次の3つのどれかです。「時刻表の上では成り立つ」、最初に引っかかった条件つきの「合う便がない」、「判断できない」
（たとえば、データのない日付。データがないことを「便がない」とは扱いません）。「合う便がない」を見るには、日付を日曜にするか
（「2026-12-06 はバスが走らない」）、帰宅の締切を11:30にします（帰りの便では間に合わない）。

**2. Analytics を開く（担当者）。** `planner` でサインインし、`/planner` を開きます。各地区からの病院の9時・10時の予約や、午前の
ショッピングモールなどの外出を要約と開ける表で示します。成り立つものが8件、合う便がないものが7件、判断できないものが1件です。
各外出を開くと理由がわかります。**Routes and stops** は公開 GTFS の路線と中立の停留所の印を OpenStreetMap の街路に重ね、
1つの地図で一緒に移動・拡大します。**Reset map view** で最初の範囲へ戻ります。地理的な背景であり、選択した旅程や検証済みの徒歩経路ではありません。参照の外出16件の下に、
共有された判定を既定で示す **Area patterns** があり、データ選択で生成サンプルに切り替えられます。公式の2020年国勢調査を示す
安中市の背景は説明と根拠・出典の詳細より後の最下部に置きます。意味の異なるデータの件数は合算しません。ダウンロード、サインアウト、地図の拡大・縮小を
含め、操作ボタンは統一した緑色です。

**3. 時刻表の変更を試す（担当者）。** `/planner/scenarios` を開き、変更を選んで比べます。どちらの変更も架空の例で、
市の案ではありません。

- 「北シャトル線（KS）の11:35の便をなくす」：悪くなる2件（hc-001、tc-001）、変わらない13件、判断できない1件。
- 「平日だけの KS 18:05の便を土曜も走らせる」：良くなる1件（hc-002）、変わらない14件、判断できない1件。

**Try your own timetable change** では、公開された便を一つ選び、その便をなくす、全停留所の時刻を最大60分早める・遅らせる、
平日・土曜・日曜のどれかに同じ便を追加する、という変更を試せます。時刻の移動は00:00〜23:59に収まる必要があります。
追加する便は元の時刻・停留所・運賃を保ち、フィードの有効期間内で、もともと便がある日にだけ走ります。運行のない日曜や祝日に
新しくサービスを作ることはできません。外出の条件を固定し、一時的な時刻表のコピーで比べるため、保存した基準は変わりません。

**4. Area patterns を見る（担当者）。** **Resident-shared checks** または **Sample checks** を選び、出発地域・目的・出発時間帯で
まとめます。`/planner/groups` から直接開くこともできます。住民が結果を明示的に共有した後、担当者が画面を読み直すと共有件数が反映されます。
両方のデータで5件未満の群を隠すため、1件共有しても表が空のことがあります。合計・出力は表示する群だけで、必要なら広い軸でまとめます。
生成サンプル120件と共有は混ぜません。時刻表の比較は固定した参照外出16件を使い、共有しても比較用の集合には加わりません。

**5. 時刻表の候補を探す（担当者）。** `/planner/options` を開き、公開された便と0〜30分の移動幅を選びます。
**Compare options** は、用意された2案に加え、選んだ便を5分刻みで早める・遅らせる案を、指定した幅まで比べます。
同じ日の範囲を外れる案は除きます。コードが、良くなる外出の多い順、次に悪くなる外出の少ない順で順位をつけます。
同順位の案はシナリオID順です。「未解決」は表示に残し、便益には数えません。**Explain ranked options** は、最上位の候補の
計算結果だけを AI に説明させる任意の操作です。AI に変更を選ばせたり、時刻表を変えさせたりはしません。

参照の外出、集計、変更比較、候補比較の根拠は、改行と字下げのある JSON でダウンロードできます。AI の説明は計算済みの根拠を
説明する任意の機能です。AI が使えない場合や回答が照合を通らない場合は、そのことを示した定型の説明が残ります。
これは時刻表の計算が失敗したという意味ではありません。

## 何が言えて、何が言えないか

- **結果の作り方：** 計算はすべてコードが行い、AI はその結果を説明します。コードは引用先の項目と一部の事実を照合しますが、
  文章中の主張をすべて検証するものではありません。
- **旅程の検証。** 開発用16件と未見5件の計21件すべてで、エンジンの結果が人手で記録した期待値と一致しました。
  運行時刻は市の PDF 時刻表で、未見のうち有効期間の境界を扱う2件は GTFS の有効日で確認しました。未見5件の期待値は最初の実行前に記録しました。
- **AI の説明。** 人が評価した20件はすべて正解で、捏造・不足・誤りは0件でした。記録済みの19件と指示文の修正後に再確認した1件を含みます。[評価記録](evals/results/r8-final-human-review-20261129.json)
- **操作性と再現性。** テスター3人が主要課題を完了しました。開発チーム外の学生が README と同じ時刻表を使い、参照外出16件の基準結果と変更2案の結果を再現しました。
- **自動テスト。** 2026年12月3日の実行で全476件が通過しました。
- **言わないこと：** バスが実際に走ること。結果は、一つのデータの写しにある公表された時刻表どおりのもので、遅れや運休は含みません。
- **候補の順位：** 限られた候補だけを比べており、すべての時刻表を探索するものではありません。順位が高くても、最適な時刻表、
  運転手や車両の確保、運行費用の実現性、実際の住民への便益を確かめたことにはなりません。
- **市の背景データ：** 人口と通勤通学の数は2020年国勢調査による安中市全域の数字です。通勤通学の数は交通手段を限定していません。
  現在の旅客流動やバス需要を表すものではなく、架空の確認に重みをつけるためにも使いません。
- **対象外：** 鉄道、タクシー、オンデマンドのあんなカー、データにないあんバス2路線。「合う便がない」は、車なしで行く手段が
  ないという意味ではありません。両端の徒歩時間は利用者が入力し、乗り換え時の徒歩時間は停留所の座標から推定します。乗り換えは片道1回までです。
- **デモであること：** 自分のパソコンの中だけで動き、アカウントと外出は架空で、予約はしません。
- **弱点：** AI の説明は長く、慎重すぎることが多いです。

## 仕組み

住民画面、担当者画面、コマンドラインは同じ判定エンジンを使い、保存データに触れるのはデータ層だけです。AI は計算結果を受け取り、
文章だけを返します。操作用のツールは持ちません。サーバーがリクエストごとに役割と保存データの所有者を確認します。
ローカルから配信する Leaflet で、GTFS の路線・停留所を OpenStreetMap の街路タイルに重ねます。投影法と移動・拡大を共有する
1つの地図です。タイルへの要求は表示中の公開地図の範囲で、個人の外出ではありません。タイルが読めなくても線と点は残り、
JavaScript が使えなければ公開座標から描いたローカルの SVG を表示します。

## データと出典

- **時刻表：** 安中市が GTFS データリポジトリで公開している[路線バスの GTFS](https://api.gtfs-data.jp/v2/organizations/annakacity/feeds/annakashi-rosenbus/files/feed.zip)
  （**CC BY 4.0**）。ダウンロードしたデータはリポジトリに入れていません。
- **すべての結果に使った写し：** 版 `2026/03/02改正-見える化ver2.6e`、85,000 バイト、SHA256
  `9977c46c8d03c473f584535df103977f6c2ee25daa6abfe84307a45eb6b171a5`。
- **有効期間：** データ自身が2026年5月15日〜2027年3月31日と示しています。市の PDF は「2026年6月1日現在」で、終わりの日はありません。
- **手の確認：** 市の PDF 時刻表（KS、LL、MS の両方向。2026年6月1日現在）。リンクは英語版にあります。
- **運賃：** データの運賃表（1回300円）。1日券500円は、市の[公共交通のご案内](https://www.city.annaka.lg.jp/page/2441.html)から
  `data/fare_passes.json` に入れました。
- **市の公式な背景データ：** `data/context/annaka.json` に **2020年国勢調査** の4つの数を収めています。人口54,907人、65歳以上
  19,753人、市外へ通勤通学する住民12,047人、市外に住み安中市へ通勤通学する人8,831人です。人口の出典は市の
  [第4次男女共同参画計画（冊子5ページ）](https://www.city.annaka.lg.jp/uploaded/attachment/10798.pdf#page=10)、通勤通学は
  [都市計画マスタープラン（冊子11ページ）](https://www.city.annaka.lg.jp/uploaded/attachment/17073.pdf#page=11)です。
  通勤通学の数は全交通手段の人数であり、1日の移動回数やバス利用者数ではありません。プロジェクトで英語の項目名と小さな数値の要約を作成し、
  元の PDF は再配布せず、CC BY の資料とも扱っていません。[市の著作権の案内](https://www.city.annaka.lg.jp/site/userguide/6997.html)を参照してください。
- **背景の数字：** 安中市地域公共交通計画（令和8〜12年度）の概要（2015年の群馬県パーソントリップ調査による）、国土交通省の
  交通空白の方針（2026年）、大仙市の乗合タクシーの調査、総務省の調査（2022年）にある江津市の事例。リンクは英語版にあります。

## 外部の素材

- 実行時：Python の標準ライブラリと SQLite。開発：pytest、Hatchling。
- AI（任意）：[Anthropic Python SDK](https://github.com/anthropics/anthropic-sdk-python) を使い、MIT Parley 経由で Amazon Bedrock 上の Claude を呼びます。
- 地図ライブラリ：[Leaflet 1.9.4](https://leafletjs.com/reference-1.9.4.html) の JavaScript と CSS を、[版を固定したソース](https://github.com/Leaflet/Leaflet/tree/v1.9.4)から
  ローカル配信し、BSD 2-Clause ライセンスを保持します。ライブラリの読込に CDN は使いません。
- 街路タイル：© [OpenStreetMap contributors](https://www.openstreetmap.org/copyright) の出典を見える位置に表示します。街路の層には
  ネット接続が必要です。[タイル利用方針](https://operations.osmfoundation.org/policies/tiles/)に従い、閲覧に応じて読み込み、通常のブラウザキャッシュを使います。
  一括ダウンロードやオフライン用の先読みはしません。
- 開発には、AI のコーディング支援（Claude Code と Codex）を使いました。
