# Unit: grouped fictional resident checks (R9a–R9b)

Related: the [journey check](r3-journey-check.md) (each check's result) and the build brief §2 (R9a, R9b, R20;
D-14, D-48). Current status is in [plan.md](../plan.md#current-status) only.

## Goal

Show the planner how many checks of fictional resident outings work by the published timetable, grouped by area,
time band and purpose (R9a), without ever showing a group of fewer than [k] checks (R9b). The rows are checks of
fictional outings, never residents (R20).

## Input and output

- **Fictional set:** `fictional/checks.json`, made by `scripts/make_fictional_checks.py` (120 records, seed
  20261125). Each record is `{"check_id", "fictional": true, "area", "purpose", "outing"}`; the outing is in the
  normal R2 format. The data layer (`load_fictional_checks`) refuses a record not marked fictional.
- **Engine:** `group_checks(rows, by=("area",), k=5)` in `src/lwd/engine/groups.py`. Each row is one checked
  outing (`area`, `purpose`, `earliest_departure`, `status`). Returns the label, `by`, `k`, the shown groups (each
  with `checks` and the count of each status), `hidden_groups` and `shown_checks`.
- **Command:** `uv run python scripts/group_checks.py [--by area] [--by purpose] [--by time_band] [--k 5]`.

## How it works

1. The generator draws, with a fixed seed: an area, then an origin stop in it; a purpose, then a destination stop
   for it; a date from Nov 26 to Dec 31, 2026 (any day, so some fall on days without service); a time band, then
   an earliest departure in it. Activity length by purpose (hospital 90, shopping 60, office 45, leisure 120
   minutes); home within 5 hours (at the latest 21:00); 5 minutes' walk at home; one transfer allowed. Areas come
   from the place names in the stop names (秋間, みのりが丘, 遠丸・城下, 原市, 磯部, 松井田).
2. The command runs the engine on every outing, then groups. Time bands come from the earliest departure: morning
   before 10:00, midday to 13:59, afternoon to 17:59, evening from 18:00.
3. R9b (D-48): a group with fewer than k = 5 checks is left out completely. Only the number of hidden groups is
   given, and `shown_checks` counts the shown groups only, so the size of a hidden group cannot be worked out by
   subtraction.

## Tests

`tests/test_groups.py` (20 tests): time-band edges; counts per status; the label says fictional checks, not
residents; a group under k leaves no trace and totals cover shown groups only; combined grouping; fixed order;
bad grouping is an error; the fictional set is labelled, unique and valid; the command on the real data hides small
groups. First run (Nov 25): by area, purpose and time band every group has at least 13 checks; area × purpose hides
10 groups. All 27 evening checks fail (the last buses leave around 19:00).

## Not in this unit

The planner screen (Alex); the planner asking the AI about the baseline (P2); ODPT reports with an age band (D-34).

## Decision log

Newest first. Old entries are not rewritten.

### 2026-11-25 11:10 — Unit created; fictional set; k = 5 (D-48)

- **Question:** where do the fictional checks come from, how are they grouped, and what is [k]?
- **Considered:** using the demo accounts' saved outings (too few, and tied to the screens); a hand-written list;
  a generated set from fixed rules. Groups of all three dimensions at once (most groups too small) or one dimension
  at a time (with combinations on request). k = 3, 5 or 10.
- **Decided (proposed by Claude Code; Taka approved the order with "k = 5 proposed" on Nov 25; Alex not recorded):**
  a generated set of 120 with a fixed seed and the procedure written in the file; one dimension by default,
  combinations with several `--by`; k = 5; only the number of hidden groups is shown.
- **Body changes:** the whole body (new unit). Tests were run red first (import error).

---

# 単位：架空の住民の判定のまとめ（R9a〜R9b）

関連：[判定の単位](r3-journey-check.md)（判定の結果）、build brief 2節（R9a、R9b、R20。D-14、D-48）。今の状態は [plan.md](../plan.md#今の状態) だけに書く。

## 目的

架空の住民の外出の判定のうち、公表の時刻表で行けるものが何件あるかを、地域・時間帯・用事ごとに担当者に見せる（R9a）。[k] 件より少ないまとまりは
決して見せない（R9b）。1行は架空の外出の判定1件で、住民ではない（R20）。

## 入力と出力

- **架空のセット：** `fictional/checks.json`。`scripts/make_fictional_checks.py` が作る（120件、seed 20261125）。各件は
  `{"check_id", "fictional": true, "area", "purpose", "outing"}` で、外出はふつうの R2 の形。データの層（`load_fictional_checks`）は、架空の印のない件を受けつけない。
- **エンジン：** `src/lwd/engine/groups.py` の `group_checks(rows, by=("area",), k=5)`。返すのは、ラベル、`by`、`k`、見せるまとまり（判定の数と結果ごとの数）、
  `hidden_groups`、`shown_checks`。
- **コマンド：** 英語版のとおり。

## しくみ

1. 決まった seed で引く：地域、その地域の出発の停留所。用事、その用事の行き先の停留所。2026/11/26〜12/31 の日付（どの曜日も。運休の日も入る）。時間帯、その中の
   出発の下限。用事ごとの滞在（病院 90、買い物 60、役所 45、行楽 120 分）。5時間以内に帰る（遅くとも 21:00）。家での徒歩 5 分。乗り換え 1 回まで。地域は
   停留所名の地名から決める（秋間、みのりが丘、遠丸・城下、原市、磯部、松井田）。
2. コマンドがすべての外出をエンジンで判定してから、まとめる。時間帯は出発の下限から：朝は 10:00 前、昼は 13:59 まで、午後は 17:59 まで、夜は 18:00 から。
3. R9b（D-48）：k = 5 件より少ないまとまりは丸ごと出さない。出すのは隠したまとまりの数だけ。`shown_checks` は見せたまとまりだけを数えるので、引き算で
   隠したまとまりの大きさは分からない。

## テスト

`tests/test_groups.py`（20件）：時間帯の境目、結果ごとの数、ラベル（架空の判定で住民ではない）、k 未満のまとまりは跡を残さず合計も見せた分だけ、組み合わせ、
決まった順、まちがったまとめ方はエラー、架空のセットは印があり重複がなく正しい形、実データでのコマンド。最初の実行（11/25）：地域・用事・時間帯のどれでも、
どのまとまりも 13件以上。地域×用事では 10 のまとまりを隠した。夜の 27件はすべて行けない（最終のバスは 19:00 ごろ）。

## この単位でやらないこと

担当者の画面（Alex）、基準について AI に聞くこと（P2）、ODPT の年代つきの報告（D-34）。

## 経緯

新しい順。過去の項目は書き換えない。

### 2026-11-25 11:10 — 単位を作った。架空のセット、k = 5（D-48）

- **問い：** 架空の判定をどこから持ってくるか。どうまとめるか。[k] はいくつか。
- **考えたこと：** デモのアカウントの保存した外出（少なすぎ、画面に縛られる）。手で書いた一覧。決まった規則で作るセット。3つを一度にまとめる（ほとんどの
  まとまりが小さすぎる）か、1つずつ（求めれば組み合わせ）か。k は 3、5、10。
- **決めたこと（Claude Code の提案。11/25 に Taka が「k は5を提案」を含む順番を承認。Alex は記録なし）：** 決まった seed で 120件を作り、手順をファイルに書く。
  既定は1つずつ、`--by` を重ねれば組み合わせ。k = 5。隠したまとまりは数だけ出す。
- **本文の変更：** 本文すべて（新しい単位）。テストは先に失敗を確かめた（import のエラー）。
