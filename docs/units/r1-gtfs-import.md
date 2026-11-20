# Unit: fixed-route data import (R1)

## Goal

Import the An-bus GTFS feed into SQLite, keeping its source, retrieval date and valid service dates (R1).
Missing values stay missing (NULL), never 0.

## Input and output

- **Input:** a GTFS zip file (`feed.zip`) and its source details.
- **Output:** a SQLite database with the GTFS tables and a `feeds` table that records where the data came from.

## Parts

| File | What it does |
|---|---|
| `scripts/fetch_gtfs.py` | Downloads the feed to `data/raw/annaka/` and writes `manifest.json`: source URL, licence, retrieval time, file hash. |
| `src/lwd/data/gtfs_import.py` | Loads `stops`, `routes`, `trips`, `stop_times`, `calendar`, `calendar_dates` and `feed_info` into SQLite. Empty values become NULL. The `feeds` table keeps source, licence, retrieval date and valid dates. |
| `tests/fixtures/mini_gtfs/` | A small hand-made GTFS feed: 2 routes, a few trips, one holiday exception. Our own data, so it can be committed. |
| `tests/test_gtfs_import.py` | Tests against the small feed. |

Python standard library (`csv`, `sqlite3`, `zipfile`, `urllib`) and `pytest`. The downloaded feed and the database
stay out of git (`data/raw/` and `*.sqlite` are in `.gitignore`).

## Tests (done when all pass)

1. Row counts match the small feed.
2. An empty value in the feed is NULL in the database, not 0 or an empty string.
3. The `feeds` table has the source, licence, retrieval date and valid dates.
4. A date removed in `calendar_dates` (a holiday) is not a service day.

Then a check on the real feed: 4 routes, 60 trips, 2,419 stop times.

## Run

```
uv sync
uv run pytest
uv run python scripts/fetch_gtfs.py   # downloads to data/raw/annaka/ and imports into data/lwd.sqlite
uv run python scripts/fetch_gtfs.py --from-disk   # re-imports the downloaded zip; checks its sha256 against manifest.json
```

## Not in this unit

- Journey search (R3)
- Fetching on a schedule or updating automatically
- Other feeds (JR, on-demand)

## Decision log

Newest first. Old entries are not rewritten.

### 2026-11-20 17:13 — Status moved out of the body (D-35)

- **Question:** under the new rule, current status is written only in README.md. What happens to the status in
  this body?
- **Decided:** moved to README.md ("Status by unit"); the body keeps the design. The removed text, kept here
  word for word:

  > **Status:** done (2026-11-13). Plan approved in the meeting. All 4 tests pass. Real feed imported: 4 routes, 60 trips,
  > 2,419 stop times, 167 stop poles (89 stop names), no missing times; Nov 15 (Sunday) and Nov 23 (holiday) have no service.
- **Body changes:** status sentences removed or replaced by pointers to README.md and the files' own records.

---

# 単位: 路線データの読み込み（R1）

## 目的

あんバスの GTFS を SQLite に読み込む。出どころ・取得日・有効な運行日も一緒に残す（R1）。
欠けた値は 0 にせず、欠けたまま（NULL）にする。

## 入力と出力

- **入力：** GTFS の zip ファイル（`feed.zip`）と、その出どころの情報
- **出力：** GTFS の表と、データの出どころを記録する `feeds` 表を持つ SQLite のデータベース

## 部品

| ファイル | 役割 |
|---|---|
| `scripts/fetch_gtfs.py` | データを `data/raw/annaka/` に落とし、`manifest.json` に出どころの URL、ライセンス、取得日時、ファイルのハッシュを書く |
| `src/lwd/data/gtfs_import.py` | `stops`、`routes`、`trips`、`stop_times`、`calendar`、`calendar_dates`、`feed_info` を SQLite に読み込む。空の値は NULL にする。`feeds` 表に出どころ・ライセンス・取得日・有効期間を残す |
| `tests/fixtures/mini_gtfs/` | 手で作った小さな GTFS。2路線・数便・祝日の例外1件。自作なのでリポジトリに入れてよい |
| `tests/test_gtfs_import.py` | 小さな GTFS を使ったテスト |

Python の標準機能（`csv`、`sqlite3`、`zipfile`、`urllib`）と `pytest` を使う。落としたデータとデータベースは
git に入れない（`data/raw/` と `*.sqlite` は `.gitignore` で除外済み）。

## テスト（全部通れば完了）

1. 件数が小さな GTFS と合う
2. 空の値は、0 や空文字ではなく NULL になっている
3. `feeds` 表に、出どころ・ライセンス・取得日・有効期間がある
4. `calendar_dates` で除かれた日（祝日）は運行日にならない

そのあと本物のデータで確かめる：4路線、60便、2,419行。

## 動かし方

英語版の「Run」を見てください。

## この単位でやらないこと

- 経路の判定（R3）
- 定期的な取得や自動更新
- ほかのデータ（JR、オンデマンド）

## 経緯

新しい順。過去の項目は書き換えない。

### 2026-11-20 17:13 — 本文から状態の記述を移した（D-35）

- **問い：** 新しい決まりでは、今の状態は README.md にだけ書く。この本文の状態の記述をどうするか。
- **決めたこと：** README.md（「単位ごとの状態」）に移し、本文は設計だけにする。外した文は、ここにそのまま残す：

  > **状態：** 完了（2026-11-13）。会議で案を承認。テスト4つすべて通過。本物のデータを読み込み済み：4路線、60便、
  > 2,419行、乗り場167（バス停名89）、欠けた時刻なし。11/15（日曜）と 11/23（祝日）は運行なし。
- **本文の変更：** 状態の文を外すか、README.md とファイル自身の記録を指す文にした。
