# Unit: journey check (R2, R3, R4)

**Status:** first version written in the Nov 13 meeting (direct buses, no walking). 15 tests pass, including the two
hand-checked outings on the real data. **The plan was not approved before the code was written. Review it together
and change anything that doesn't fit.** Choices still to approve: direct buses and no walking;
the result codes below; the earliest departure and return deadline in the two hand-checked outings (09:00 / 13:00
and 15:30 / 20:00).

## Goal

Given one outing, check in code whether it works by the published timetable: outward journey, time at the
destination, return journey (R3). Return one result with its reason (R4).

## Input (R2)

```json
{
  "outing_id": "hc-001",
  "date": "2026-11-17",
  "origin": "みのりが丘３番街",
  "destinations": [{ "stop": "ベイシアモール入口", "activity_min": 60 }],
  "earliest_departure": "09:00",
  "return_deadline": "13:00",
  "max_walk_min": 0,
  "max_transfers": 0
}
```

- `origin` and `stop` are stop names as written in the timetable. A name can cover several stop poles.
- **Decided (Nov 13):** keep stop names, because we only build for Annaka. In the An-bus feed every name is one
  place (poles with the same name are at most 113 m apart). Revisit if we add a feed from another area, or a feed
  whose names clash. Screens should offer a list of stops rather than free typing (names use full-width digits,
  e.g. ３).
- `destinations` is a list. The class version uses one destination.
- First version: direct buses only (`max_transfers: 0`) and no walking (`max_walk_min: 0`). Walking and transfers
  come later.

## Output (R4)

Same shape as the build brief:

```json
{
  "outing_id": "hc-001",
  "status": "works_by_timetable",
  "reason_code": "ok",
  "reason": "...",
  "outward": { "trip_id": "...", "depart": "09:18", "arrive": "09:47" },
  "activity": { "start": "09:47", "end": "10:47" },
  "return": { "trip_id": "...", "depart": "12:07", "arrive": "12:28" },
  "assumptions": { "max_walk_min": 0, "max_transfers": 0 },
  "data_version": "<feed_id> <feed_version>"
}
```

| status | reason_code | When |
|---|---|---|
| `works_by_timetable` | `ok` | Outward and return journeys exist and the return arrives by the deadline |
| `no_suitable_journey` | `no_service_on_date` | No bus runs on that date |
| `no_suitable_journey` | `no_outward_trip` | No bus from the origin reaches the destination after the earliest departure |
| `no_suitable_journey` | `return_after_last_departure` | The last bus back leaves before the activity ends |
| `no_suitable_journey` | `return_after_deadline` | A bus back exists, but it arrives after the deadline |
| `no_suitable_journey` | `no_return_trip` | No bus goes from the destination back to the origin that day |
| `unable_to_determine` | `unknown_stop` | A stop name is not in the timetable |
| `unable_to_determine` | `date_outside_timetable` | The date is outside the timetable's valid dates |
| `unable_to_determine` | `missing_time` | A needed stop time is missing in the data |

## How it works

1. The data layer loads the trips that run on the date, each with its stops in order (`src/lwd/data/timetable.py`).
2. The engine (`src/lwd/engine/journey.py`) uses only that list, never the database.
3. Outward: the earliest arrival at the destination, boarding at the origin no earlier than `earliest_departure`
   and getting off later on the same trip. A trip may pass the same stop twice (loop routes).
4. Activity: arrival time plus `activity_min`.
5. Return: the earliest arrival back at the origin, boarding at the destination no earlier than the activity end.

## Tests

- Small test feed: works; return after the deadline; holiday; unknown stop; missing time; no outward trip.
- Hand-checked outings on the real An-bus data (skipped if the data has not been downloaded):
  1. Tue Nov 17: Minorigaoka 3-bangai 09:18 → Beisia Mall entrance 09:47, 60 min, back on the 12:07 → 12:28
     (the 10:25 trip skips the mall). **works_by_timetable**.
  2. Sat Nov 14: 15:58 → 16:27, 60 min, no later trip to the mall on Saturdays.
     **no_suitable_journey / return_after_last_departure**.

## Not in this unit

Walking between stops, transfers, more than one destination in a day, on-demand, screens.

---

# 単位: 外出の判定（R2、R3、R4）

**状態：** 11/13 の会議で最初の版を作成（乗り換えなし・歩きなし）。テスト15件すべて通過。本物のデータで手で確かめた
2件も含む。**案を承認する前にコードを書いた。2人で見直し、合わないところは直す。** 承認が要る点：乗り換えなし・歩きなし、下の結果の理由、手で確かめた2件の出発できる時刻と帰りの期限（9:00／13:00、
15:30／20:00）。

## 目的

外出1回について、時刻表の上で成り立つかをコードで判定する。行き、目的地での時間、帰りまで（R3）。結果を理由と
一緒に1つ返す（R4）。

## 入力（R2）

上の英語版の JSON の形。
- `origin` と `stop` は時刻表にあるバス停の名前。1つの名前に乗り場が複数あることがある
- **決定（11/13）：** 安中市だけで作るので、バス停は名前のままにする。あんバスでは同じ名前は同じ場所（同じ名前の乗り場は
  最大113m の範囲）。別の地域のデータや、名前がぶつかるデータを足すときに見直す。画面では、自由に打たせずバス停の
  一覧から選ばせる（名前に全角の数字が入る。例：３）
- `destinations` はリスト。授業版では目的地は1件
- 最初の版は、乗り換えなし（`max_transfers: 0`）・歩きなし（`max_walk_min: 0`）。歩きと乗り換えは後で足す

## 出力（R4）

build-brief と同じ形。状態と理由は英語版の表のとおり。
- 時刻表上は成立／その日はバスがない／行きの便がない／用事が終わる前に最終便が出る／帰りが期限に間に合わない／
  その日は帰る方向の便がそもそもない
- 判定できない：バス停の名前が時刻表にない／日付が時刻表の有効期間の外／必要な時刻がデータにない

## しくみ

1. データの層が、その日に走る便を、停まる順のバス停と一緒に読み込む（`src/lwd/data/timetable.py`）
2. 判定エンジン（`src/lwd/engine/journey.py`）はその一覧だけを使い、データベースには触らない
3. 行き：`earliest_departure` 以降に出発地で乗り、同じ便のあとのほうで目的地に一番早く着く便
   （ループの路線では、同じバス停を2回通ることがある）
4. 用事：着いた時刻に `activity_min` を足す
5. 帰り：用事が終わってから目的地で乗り、出発地に一番早く着く便

## テスト

- 小さな見本の時刻表：成立／期限に間に合わない／祝日／ないバス停／時刻の欠け／行きの便がない
- 本物のあんバスで手で確かめた2件（データを落としていなければ飛ばす）
  1. 11/17（火）：みのりが丘３番街 9:18 → ベイシアモール入口 9:47、用事60分、帰り 12:07 → 12:28
     （10:25 の便はベイシアに寄らない）。**時刻表上は成立**
  2. 11/14（土）：15:58 → 16:27、用事60分、土曜はそのあとベイシアに寄る便がない。
     **適した便なし（用事が終わる前に最終便が出る）**

## この単位でやらないこと

バス停の間の歩き、乗り換え、1日に複数の目的地、オンデマンド、画面。
