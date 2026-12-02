# Unit: scenario comparison (R6)

Related: the [journey check](r3-journey-check.md) (the engine used for every outing) and the build brief §2 (R6,
scenario S3). Current status is in [plan.md](../plan.md#current-status) only.

## Goal

When the planner applies a predefined timetable change, label each reference outing **improved**, **worsened**,
**unchanged** or **unresolved** compared with the published timetable (R6), with a short reason.

## Input

A scenario file in `scenarios/` (one file per change set):

```json
{
  "scenario_id": "s1-remove-ks-1135",
  "title": "Cut the 11:35 North Shuttle (KS) trip",
  "changes": [{ "op": "remove_trip", "trip_id": "2平日土曜_11時35分_系統1102" }],
  "source": "...",
  "expected_effects": { "tc-001": { "label": "worsened", "why": "..." } },
  "expected_check": "..."
}
```

| op | Fields | Effect |
|---|---|---|
| `remove_trip` | `trip_id` | The trip does not run |
| `shift_trip` | `trip_id`, `minutes` | Every stop of the trip moves by that many minutes (may be negative) |
| `add_copy` | `trip_id`, `new_trip_id`, `minutes`, `on` (weekdays) | A copy of the trip, shifted, runs on those weekdays, only on days that have some service (not on a holiday with no buses); it keeps the route, stops and fare |

A change to a trip that does not run on that day does nothing that day. A `trip_id` that is not in the feed is an
error, never ignored. `expected_effects` and `expected_check` are for tests and review; the engine ignores them.

## Output

For each outing in `outings/`: `label`, `why` (before and after in one line), and both full results; plus counts
per label. Command:

```
uv run python scripts/compare_scenario.py scenarios/s1-remove-ks-1135.json
```

## How it works

1. The data layer loads the day's timetable (`load_day`) and every trip of the feed (`load_trips`), and reads the
   scenario file (`load_scenario`). The database is never changed.
2. The engine (`src/lwd/engine/scenarios.py`) applies the changes to a copy of the day (`apply_changes`) and runs
   the same journey check on both.
3. `classify(before, after)`:
   - **unresolved** if either result is `unable_to_determine`;
   - **improved** if it failed before and works after; **worsened** for the opposite;
   - if both work: getting home earlier is improved, later is worsened; at the same home time, leaving home later
     is improved and earlier is worsened;
   - otherwise **unchanged** (including both failing, even for a different reason).

## Scenarios (frozen Nov 24, D-44)

| Scenario | Change | Expected effects on the 6 outings |
|---|---|---|
| `s1-remove-ks-1135` | Remove the 11:35 KS trip | hc-001 and tc-001 **worsened** (the next KS back is after 13:00); hc-002, hc-003, hc-004 unchanged; hc-005 unresolved |
| `s2-saturday-ks-1805` | Run the weekday-only 18:05 KS on Saturdays too | hc-002 **improved** (home 18:58, before 20:00); hc-001, hc-003, hc-004, tc-001 unchanged; hc-005 unresolved |

The expected effects were reasoned from the city's KS timetable PDF, not from the engine, and are compared with
the engine in `tests/test_scenarios.py`. Both scenarios are fictional, not city proposals.

## Tests

`tests/test_scenarios.py`: remove, shift and copy on a made-up day; the original day is not altered; a copy runs
only on the given weekdays and not on a day without service; a change to a trip not running that day does nothing;
an unknown trip is an error; scenario files are validated; each label and its reason; the data layer loads trips
that do not run on Saturdays; both real scenarios match their expected effects; together they show help and harm;
the command exits 2 without a database and prints labels and counts.

## Not in this unit

Changes the planner types in (R6 option B), searching for the best change (R17, D-32), estimates of residents
affected (D-27), screens (Alex), comparison with a stored baseline snapshot (the comparison recomputes the
"before" result from the same feed).

## Decision log

Newest first. Old entries are not rewritten.

### 2026-11-29 15:41:50.717 — Locate the ODPT alternative-suggestion proposal (D-32/D-33)

- **Question:** during the p16 review, Alex asked whether suggesting alternatives was already planned for ODPT.
- **Existing proposal:** OR12 and candidate R17 search over shifts of existing trips, bounded by at most [k] shifts of at most [s] minutes; those limits are not yet chosen. R18 reports which failing outings become possible, which working outings become unsuccessful, and the operating assumptions. The option table starts with shifting trips; adding a trip is a later extension. Code would calculate candidate effects and AI would explain the evaluated evidence.
- **Scope distinction:** D-32 and the D-33 build order remain open proposals: change search is the proposed second ODPT stage. Separately, OR6/candidate R12 concern resident alternatives such as another time or on-demand service, conditional on available data, with the Anna-car data check planned for December 4. This does not establish that a replacement for the 11:35 cut has been evaluated.
- **Decision:** clarification of the existing proposal only; no new approval, scope change, implementation or p16 grade. Current implementation status stays in plan.md.

### 2026-11-29 03:30:04.424 — Clarify specified changes versus searching for replacements

- **Question:** after accepting the p16 fallback correction, Alex asked whether evaluating alternative timetables belongs now or in ODPT.
- **Clarification:** R6 already evaluates the two specified changes in D-44; the engine's remove/shift/copy operations also support a developer-authored scenario through the CLI, while the web comparison allowlist exposes only the two agreed scenarios. p16's supplied comparison contains no evaluated replacement for its cut. The Saturday addition is a separate scenario, not evidence that it repairs the 11:35 removal.
- **Guidance:** a single explicitly defined replacement could be evaluated as a bounded extension using the same inputs and timetable-copy comparison; creating a planner editor or automatically searching/ranking replacements is the ODPT direction in OR12/R17 and open D-32. Operating constraints would need to be specified, and AI would explain code-calculated comparisons. Recommend retaining the two agreed class scenarios while completing human testing and the final recording.
- **Decision:** this answers a scope question; it does not approve a new scenario, accept D-32 or implement a feature. No contract or status change.

### 2026-11-24 14:09 — Unit created; scenario format, rules and two scenarios (D-44)

- **Question:** how are timetable changes written, how is each outing labelled, and which two changes are frozen?
- **Considered:** the proposal at 14:04: one change that harms and one that helps; labels against the result
  without the change; changes as JSON operations applied in memory.
- **Decided:** as above (Taka, 14:06: "それでいい、すすめて"). One detail added while building: when both results work
  and get home at the same time, leaving home later counts as improved. Alex's agreement on the frozen scenarios
  is not recorded yet.
- **Body changes:** the whole body (new unit). Tests first: `tests/test_scenarios.py` (23 tests) failed before the
  code; 208 tests pass.

---

# 単位：シナリオ比較（R6）

関連：[判定の単位](r3-journey-check.md)（すべての外出に使う判定エンジン）、build brief 2節（R6、シナリオ S3）。今の状態は [plan.md](../plan.md#今の状態) だけに書く。

## 目的

担当者が決めておいた時刻表の変更を当てたとき、参照の外出それぞれを、公表どおりの時刻表と比べて **改善**・**悪化**・**不変**・**未解決** に分け（R6）、
短い理由を付ける。

## 入力

`scenarios/` の JSON ファイル（変更の組ごとに1つ）。形は英語版のとおり。

| op | 項目 | 効果 |
|---|---|---|
| `remove_trip` | `trip_id` | その便を走らせない |
| `shift_trip` | `trip_id`、`minutes` | その便のすべての停留所の時刻をずらす（負もよい） |
| `add_copy` | `trip_id`、`new_trip_id`、`minutes`、`on`（曜日） | その便を写してずらしたものを、その曜日に走らせる。何かしらバスが走る日だけ（バスのない祝日には足さない）。路線・停留所・運賃はそのまま |

その日に走らない便への変更は、その日は何もしない。フィードにない `trip_id` はエラーにし、無視しない。`expected_effects` と `expected_check` はテストと確認のためで、
エンジンは使わない。

## 出力

`outings/` の外出ごとに `label`、`why`（前と後を1行で）、両方の結果。ラベルごとの件数。コマンドは英語版のとおり。

## しくみ

1. データの層がその日の時刻表（`load_day`）とフィードのすべての便（`load_trips`）を読み、シナリオのファイルを読む（`load_scenario`）。データベースは変えない
2. エンジン（`src/lwd/engine/scenarios.py`）が、その日の写しに変更を当て（`apply_changes`）、両方に同じ判定をかける
3. `classify(before, after)`：
   - どちらかが `unable_to_determine` なら **未解決**
   - 前は成り立たず後は成り立つなら **改善**、逆なら **悪化**
   - 両方成り立つなら、家に早く着けば改善、遅ければ悪化。同じ時刻なら、家を遅く出られれば改善、早く出なければならなければ悪化
   - それ以外は **不変**（両方成り立たない場合は、理由が違っても不変）

## シナリオ（11/24 に固めた、D-44）

| シナリオ | 変更 | 6件の外出への効果（見込み） |
|---|---|---|
| `s1-remove-ks-1135` | 11:35 発の KS をなくす | hc-001 と tc-001 が **悪化**（次の KS では 13:00 に間に合わない）。hc-002、hc-003、hc-004 は不変。hc-005 は未解決 |
| `s2-saturday-ks-1805` | 平日だけの 18:05 発の KS を土曜も走らせる | hc-002 が **改善**（18:58 に帰宅、20:00 より前）。hc-001、hc-003、hc-004、tc-001 は不変。hc-005 は未解決 |

効果の見込みは、エンジンではなく市の KS 時刻表 PDF から考えたもので、`tests/test_scenarios.py` でエンジンと比べる。どちらのシナリオも架空で、市の案ではない。

## テスト

`tests/test_scenarios.py`：作り物の1日で、なくす・ずらす・写す。元の日は変わらない。写した便は指定の曜日だけ、バスのない日には足さない。その日に走らない便への
変更は何もしない。ない便はエラー。シナリオのファイルの形を確かめる。ラベルと理由。データの層が土曜に走らない便も読む。実データの2つのシナリオが見込みと
一致。2つで改善と悪化の両方を示す。データベースがなければコマンドは 2 で終わり、あればラベルと件数を出す。

## この単位でやらないこと

担当者が打ち込む変更（R6 の案 B）、いちばんよい変更を探す（R17、D-32）、影響を受ける住民の推計（D-27）、画面（Alex）、保存した基準のスナップショットとの比較
（比較では「前」の結果を同じフィードから計算し直す）。

## 経緯

新しい順。過去の項目は書き換えない。

### 2026-11-29 15:41:50.717 — ODPTの代替案提案の位置づけを確認（D-32/D-33）

- **問い：** p16の確認中、代替案を提案する機能がODPT向けの計画にすでにあるかをAlexが尋ねた。
- **既存の案：** OR12と候補R17では、既存便を1本あたり最大[s]分、最大[k]本までずらす範囲で探索する。上限値は未決。R18は解決する外出、成立しなくなる外出と運行の前提を示す。選択肢表では便の時刻移動から始め、便の追加は後の拡張。候補の影響をコードで計算し、AIは評価された根拠を説明する。
- **範囲の区別：** D-32とD-33の作業順は未決の案で、変更探索はODPTの第2段階として提案されている。別にOR6・候補R12では住民向けの別の時間やオンデマンドの代替を扱うが、利用可能なデータが条件。Anna-carのデータ確認は12月4日の予定。11:35便の削減を補う代替案が評価済みという意味ではない。
- **決定：** 既存案の説明だけで、新しい承認・範囲変更・実装・p16の採点は行わない。実装の現状はplan.mdに置く。

### 2026-11-29 03:30:04.424 — 指定した変更の評価と代替案の探索を区別

- **問い：** p16の定型文の修正を受け入れたうえで、代替時刻表の評価を今行うかODPTで行うかをAlexが尋ねた。
- **整理：** R6はD-44の指定済み2変更を評価する。エンジンの削除・時刻移動・コピー操作は開発者が書いた追加シナリオをCLIで評価できるが、画面の許可リストは合意した2件のみ。p16へ渡す比較には削減を補う代替案の評価がなく、土曜の追加は別のシナリオで11:35削減を補える根拠ではない。
- **案内：** 明確に指定した代替案1件なら、同じ入力と時刻表コピーによる比較を用いる限定した拡張として評価できる。担当者の編集画面や代替案の自動探索・順位付けはOR12/R17と未決のD-32にあるODPTの方向。運行制約を定め、AIはコードによる比較結果を説明する。授業では合意済み2件を維持し、人による確認と最終録画を終えることを推奨する。
- **決定：** 範囲への質問に答えたもので、新シナリオの承認、D-32の採用、機能実装ではない。契約や状態は変更しない。

### 2026-11-24 14:09 — 単位を作った。シナリオの形、決まり、2つのシナリオ（D-44）

- **問い：** 時刻表の変更をどう書き、外出をどう分け、どの2つの変更を固めるか。
- **考えたこと：** 14:04 の提案：困る変更と助かる変更を1つずつ。変更なしの結果と比べて分ける。変更は JSON の操作で、読み込んだあとの時刻表に当てる。
- **決めたこと：** 上のとおり（Taka、14:06「それでいい、すすめて」）。作る途中で1つ足した：両方成り立ち、家に着く時刻が同じなら、家を遅く出られるほうを改善とする。
  固めたシナリオについての Alex の合意はまだ記録がない。
- **本文の変更：** 本文すべて（新しい単位）。テストを先に書いた：`tests/test_scenarios.py`（23件）がコードの前に失敗した。テストは208件通過。
