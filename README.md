# Life Without Driving

Life Without Driving lets residents who cannot drive check in advance whether they can get to a hospital or a shop
by bus and back home, and lets the city's transport planner check, before changing a timetable, whose outings the
change would break. It is built for Annaka, Gunma, Japan.

**Video:** (link to be added) · English first; Japanese below.

## Background

In Annaka, 78% of trips are by car and 0.1% by bus, and about 30% of residents live outside the reach of public
transport (Annaka City transport plan). Japan's transport ministry (MLIT) addresses such transport gaps in its 2026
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

- **Residents:** enter an appointment time and when to be home, and check whether the day's outing works by the
  published timetable and what it costs. If it does not work, the app shows the first condition that fails.
- **Planner, before a timetable change:** apply a proposed change to 16 typical outings checked by hand, and compare
  which get better and which get worse.
- **Planner, where outings fail:** see the patterns that pooled resident checks would show, using 120 fictional
  checks. It counts the outings that work by district, purpose and time of day.

## Run it

You need Python 3.9 or later. Run from the repository root.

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

- **Sign in** as `resident-a`, `resident-b` or `planner`. `setup_demo.py` writes their passwords only to
  `secrets/demo-accounts.txt` (ignored by Git). Run it once; it will not overwrite existing accounts.
- **Tests:** `python -m pytest -q`, using the Python inside `.venv`.
- **Same data as our results:** `fetch_gtfs.py` downloads the current feed, which may have changed. To use the exact
  snapshot behind the results below, place it at `data/raw/annaka/feed.zip` with its `manifest.json` and run
  `fetch_gtfs.py --from-disk`, which checks the file's hash (see [Data](#data)).
- `--romaji` adds romanised readings of the official stop names; it does not translate them.

**AI explanation (optional).** It uses the MIT Parley API. Without it, every result still shows its fixed reason.
To turn it on, install the extra (`pip install -e ".[ai]"`) and put three lines in a `.env` file at the repository
root (ignored by Git; never share the key):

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

Every result is one of three: "works by the published timetable", "no suitable journey" with the first condition
that fails, or "unable to determine" (for example, a date the data do not cover; missing data is never read as "no
bus"). To see "no suitable journey", change the date to a Sunday ("No bus runs on 2026-12-06") or "Be home by" to
11:30 (the bus back gets home too late).

**2. See the 16 typical outings (planner).** Sign in as `planner`. The outings, such as 9:00 and 10:00 hospital
appointments and morning trips to a shopping mall from different districts, appear on a map and in a table: 8 work,
7 have no suitable journey, 1 is unable to determine. Open any outing to see why.

**3. Test a timetable change (planner).** Open `/planner/scenarios`, choose a change and compare. Both changes are
fictional examples, not city proposals.

- *Cut the 11:35 North Shuttle (KS) trip:* 2 outings get worse (hc-001 and tc-001), 13 are unchanged, 1 is unresolved.
- *Run the weekday-only 18:05 KS trip on Saturdays too:* 1 outing gets better (hc-002), 14 are unchanged, 1 is unresolved.

**4. See where outings fail (planner).** Open `/planner/groups` and group the 120 fictional checks (six districts;
hospital, shopping, office and leisure) by district, purpose or time of day. Every evening outing fails, because the
last buses leave around 19:00. Groups smaller than five are hidden so that no individual can be picked out.

Every planner page offers a JSON download of its evidence and an optional AI explanation.

## What it can and cannot claim

- **How results are made:** code does every calculation; the AI only explains results that code has already
  calculated, and code checks every figure it cites.
- **Checked:** 21 outings checked by hand against the city's PDF timetables all match the engine, including 5
  held-out cases written before the engine first ran on them. In a 20-question test, the AI invented no times,
  fares or stops. 322 automated tests pass.
- **Not claimed:** that a bus will actually run. Results follow the published timetable for one data snapshot, with
  no delays or cancellations.
- **Out of scope:** rail, taxis, the on-demand Anna-car and the two An-bus lines missing from the data. "No suitable
  journey" does not mean no car-free trip exists. Walking time is the user's estimate; one transfer at most.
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
- The map is drawn locally from the data; no map service is used.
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
- **Background figures:** [Annaka City public transport plan, FY2026–2030 (summary)](https://www.city.annaka.lg.jp/uploaded/attachment/20228.pdf),
  citing the 2015 Gunma person-trip survey; [MLIT transport-gap policy (2026)](https://www.mlit.go.jp/sogoseisaku/transport/content/002005747.pdf);
  [Daisen City shared-taxi survey](https://www.city.daisen.lg.jp/uploads/contents/archive_0000001524_00/03_H30_noriai.pdf);
  Gotsu City case from a Ministry of Internal Affairs and Communications survey (2022).

## Outside material

- Runtime: Python standard library and SQLite. Development: pytest, Hatchling.
- Optional AI: MIT Parley (MIT-managed; Claude models on Amazon Bedrock) through the `anthropic` Python package
  (Apache 2.0).
- AI coding assistants (Claude Code and Codex) were used during development.

---

# Life Without Driving（日本語）

Life Without Driving は、運転できない住民が、バスで通院や買い物に行って帰ってこられるかを前もって確かめ、市の交通担当者が、
時刻表を変える前にどの住民の外出が成り立たなくなるかを確かめるためのウェブアプリです。舞台は群馬県安中市です。

**動画：**（リンクを追加予定）

## 背景

安中市では移動の78%が車で、バスは0.1%です。住民の約30%は公共交通の圏外に住んでいます（安中市地域公共交通計画）。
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

- **住民：** 予約の時刻と帰宅の締切を入れ、その日の外出が時刻表の上で成り立つか、運賃はいくらかを確かめます。成り立たない
  ときは、最初に引っかかった条件を示します。
- **担当者（改正の事前比較）：** 時刻表の変更案を、手で検証した典型的な外出16件に当て、どれが良くなり、どれが悪くなるかを比べます。
- **担当者（成り立たない場所の把握）：** 住民の確認が集まったときに見えるはずの傾向を、架空の確認120件で示します。地区・目的・
  時間帯ごとに、成り立つ件数を数えます。

## 動かし方

Python 3.9 以上が必要です。リポジトリの一番上のフォルダで、英語版「Run it」のコマンドを実行します（Windows は PowerShell、
macOS / Linux は bash）。

**http://localhost:8000/** を開きます。止めるときは **Ctrl+C** です。`resident-a`、`resident-b`、`planner` のどれかで
サインインします。パスワードは、`setup_demo.py` が `secrets/demo-accounts.txt`（Git には入りません）にだけ書きます。

`fetch_gtfs.py` は最新のデータを取得するため、中身が変わっていることがあります。下の結果と同じデータを使うときは、写しを
`data/raw/annaka/feed.zip`（と `manifest.json`）に置き、`fetch_gtfs.py --from-disk` を使います。AI の説明は任意で、
MIT Parley の鍵を `.env` に書くと使えます。なくても、決まった文の説明が出ます。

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

結果は次の3つのどれかです。「時刻表の上では成り立つ」、最初に引っかかった条件つきの「合う便がない」、「判断できない」
（たとえば、データのない日付。データがないことを「便がない」とは扱いません）。「合う便がない」を見るには、日付を日曜にするか
（「2026-12-06 はバスが走らない」）、帰宅の締切を11:30にします（帰りの便では間に合わない）。

**2. 典型的な外出16件を見る（担当者）。** `planner` でサインインします。各地区からの病院の9時・10時の予約や、午前の
ショッピングモールなどの外出が、地図と表に出ます。成り立つものが8件、合う便がないものが7件、判断できないものが1件です。
各外出を開くと理由がわかります。

**3. 時刻表の変更を試す（担当者）。** `/planner/scenarios` を開き、変更を選んで比べます。どちらの変更も架空の例で、
市の案ではありません。

- 「北シャトル線（KS）の11:35の便をなくす」：悪くなる2件（hc-001、tc-001）、変わらない13件、判断できない1件。
- 「平日だけの KS 18:05の便を土曜も走らせる」：良くなる1件（hc-002）、変わらない14件、判断できない1件。

**4. どこで成り立たないかを見る（担当者）。** `/planner/groups` を開き、架空の確認120件（6地区。通院・買い物・用事・余暇）を
地区・目的・時間帯でまとめます。夕方以降の外出はすべて成り立ちません。最終便が19時ごろに出るためです。5件未満のまとまりは、
個人がわからないように隠します。

担当者のどのページでも、根拠を JSON でダウンロードでき、AI の説明（任意）も使えます。

## 何が言えて、何が言えないか

- **結果の作り方：** 計算はすべてコードが行います。AI は、コードが計算した結果を説明するだけで、引用する数字はコードが照合します。
- **確かめたこと：** 市の PDF 時刻表と手で照らした21件が、すべてエンジンと一致しました（エンジンを走らせる前に作った未見の
  5件を含みます）。20問の評価で、AI は時刻・運賃・バス停を作りませんでした。自動テスト322件が通過しています。
- **言わないこと：** バスが実際に走ること。結果は、一つのデータの写しにある公表された時刻表どおりのもので、遅れや運休は含みません。
- **対象外：** 鉄道、タクシー、オンデマンドのあんなカー、データにないあんバス2路線。「合う便がない」は、車なしで行く手段が
  ないという意味ではありません。徒歩の時間は利用者の見積もりで、乗り換えは1回までです。
- **デモであること：** 自分のパソコンの中だけで動き、アカウントと外出は架空で、予約はしません。
- **弱点：** AI の説明は長く、慎重すぎることが多いです。

## データと出典

- **時刻表：** 安中市が GTFS データリポジトリで公開している[路線バスの GTFS](https://api.gtfs-data.jp/v2/organizations/annakacity/feeds/annakashi-rosenbus/files/feed.zip)
  （**CC BY 4.0**）。ダウンロードしたデータはリポジトリに入れていません。
- **すべての結果に使った写し：** 版 `2026/03/02改正-見える化ver2.6e`、85,000 バイト、SHA256
  `9977c46c8d03c473f584535df103977f6c2ee25daa6abfe84307a45eb6b171a5`。
- **有効期間：** データ自身が2026年5月15日〜2027年3月31日と示しています。市の PDF は「2026年6月1日現在」で、終わりの日はありません。
- **手の確認：** 市の PDF 時刻表（KS、LL、MS の両方向。2026年6月1日現在）。リンクは英語版にあります。
- **運賃：** データの運賃表（1回300円）。1日券500円は、市の[公共交通のご案内](https://www.city.annaka.lg.jp/page/2441.html)から
  `data/fare_passes.json` に入れました。
- **背景の数字：** 安中市地域公共交通計画（令和8〜12年度）の概要（2015年の群馬県パーソントリップ調査による）、国土交通省の
  交通空白の方針（2026年）、大仙市の乗合タクシーの調査、総務省の調査（2022年）にある江津市の事例。リンクは英語版にあります。

## 外部の素材

- 実行時：Python の標準ライブラリと SQLite。開発：pytest、Hatchling。
- AI（任意）：MIT Parley（MIT が管理。Amazon Bedrock 上の Claude）を、`anthropic` パッケージ（Apache 2.0）で呼びます。
- 開発には、AI のコーディング支援（Claude Code と Codex）を使いました。
