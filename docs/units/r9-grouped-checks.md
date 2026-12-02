# Unit: grouped resident-shared and sample checks (R9a–R9b)

Related: the [journey check](r3-journey-check.md) (each check's result) and the build brief §2 (R9a, R9b, R20;
D-14, D-48, D-58). Current status is in [plan.md](../plan.md#current-status) only.

## Goal

Show the planner how many checks work by the published timetable, grouped by origin area, earliest-departure time
band and purpose (R9a), with groups smaller than five omitted (R9b). Two sources remain separate: explicitly
shared checks from the local resident workspace and the generated 120-check sample (R20). Counts are checks, not
people or measured city demand. The fixed reference baseline is a third, separate set.

## Input and output

- **Resident-shared source (D-58):** a resident explicitly shares a server-calculated result after reviewing its
  coarse summary. The report store holds area, purpose, departure time band, status and feed identity, plus an
  internal owner and digest to reject duplicate submissions. It does not hold exact stops, outing date or raw
  journey details. The planner receives suppressed aggregates only, never owner identifiers or individual reports.
- **Purpose input:** `hospital`, `shopping`, `office`, `leisure`, `other`, `unspecified` (Prefer not to say).
  It is optional, retained through confirmation, next-day calculation and private save, and does not affect routing.
  Older outing inputs without purpose remain valid. Selecting a purpose alone does not share the outing.
- **Fictional set:** `fictional/checks.json`, made by `scripts/make_fictional_checks.py` (120 records, seed
  20261125). Each record is `{"check_id", "fictional": true, "area", "purpose", "outing"}`; the outing is in the
  normal R2 format. The data layer (`load_fictional_checks`) refuses a record not marked fictional.
- **Engine:** `group_checks(rows, by=("area",), k=5)` in `src/lwd/engine/groups.py`. Each row is one checked
  outing (`area`, `purpose`, `earliest_departure`, `status`). Returns the label, `by`, `k`, the shown groups (each
  with `checks` and the count of each status), `hidden_groups` and `shown_checks`.
- **Command:** `uv run python scripts/group_checks.py [--by area] [--by purpose] [--by time_band] [--k 5]`.
  This command still describes the generated sample source; resident reports use the authenticated web workflow.

## Resident reporting and aggregation (D-58)

1. **Share with planner** is separate from calculation and **Save to my outings**. The preview identifies the
   coarse fields, grouping threshold and selected timetable. Submitting requires the resident session, CSRF
   token and unchanged signed inputs; the server recomputes the result instead of accepting a claimed outcome.
2. The report stores the selected purpose, not a purpose inferred from the destination. Area uses the explicit
   origin-stop mapping for the six sample areas; an unmapped origin remains unassigned. Morning is before 10:00,
   midday ends at 13:59, afternoon at 17:59 and evening starts at 18:00. All three result statuses may be shared;
   an unknown result does not become a failed journey.
3. The same account resubmitting identical checked inputs and feed identity adds no second check. A report is
   stored separately from private outings. Merely reviewing, calculating, saving or asking AI creates no report.
   Planner reads do not create tables or migrate storage; a missing report table is an empty source.
4. **Area patterns** defaults to resident-shared checks and offers a source selector for the 120 sample checks.
   Reports are filtered to the selected feed identity and grouped without mixing timetable versions or sources.
   Reloading the planner view reads new reports. Groups with fewer than five checks are hidden; only the number
   of hidden groups is reported, and totals cover displayed groups. Exports and AI receive the same filtered
   aggregates. This threshold is a display rule, not a proof of anonymity or representative demand.
5. No report is sent to a city service. The local authenticated class workflow does not change the separate
   open ODPT public no-store/report-preview proposal. Reports do not enter the 16-reference-outing scenario
   comparisons, the bounded option ranking or the generated sample file.

## How the generated sample works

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

The planner's visual layout; explanation grading (P2); adding shared inputs to timetable scenario comparisons;
and the separate public ODPT report preview or age-band proposal (D-31, D-34). Verification must exercise purpose
validation, explicit consent, repeated-submit idempotence, roles/CSRF, feed separation, k=5 at four versus five
reports, hidden-data exclusion from HTML/JSON/AI, and unchanged private saves/reference/sample sets.

## Decision log

Newest first. Old entries are not rewritten.

### 2026-12-02 12:16:28.133 (Boston) — Add purpose and explicit resident reporting (D-58)

- **Request:** Alex asked for a resident purpose dropdown and a reporting/aggregation flow supplying submissions
  to the planner, since purpose is already displayed in the grouped screen.
- **Considered:** automatically exposing saved outings; mixing new submissions into the generated set; or a
  separate explicit report with coarse fields and source-specific aggregates.
- **Choice authorized by Alex:** the separate report flow above, with optional purpose, known-area mapping,
  duplicate protection, retained feed identity and k=5. Taka's confirmation is unrecorded; D-58 remains open in
  the joint decision register. This authorizes implementation, not a claim of completed human validation.
- **Body changes:** distinguish both sources, add purpose and reporting contracts, and state the boundary with
  private history, fixed reference comparisons and the separate ODPT public proposal.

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

# 単位：共有された住民の判定とサンプルの集計（R9a〜R9b）

関連：[判定の単位](r3-journey-check.md)（判定の結果）、build brief 2節（R9a、R9b、R20。D-14、D-48、D-58）。今の状態は [plan.md](../plan.md#今の状態) だけに書く。

## 目的

時刻表で成り立つ判定の件数を出発地域・出発時間帯・目的で担当者に示し（R9a）、5件未満の群は省く（R9b）。
ローカルの住民画面から明示的に共有した判定と、生成サンプル120件は別のデータとして扱う（R20）。件数は判定であり、人数や市の実測需要ではない。
固定した参照基準も別の集合である。

## 入力と出力

- **住民の共有（D-58）：** 住民はサーバー計算済み結果の粗い要約を確認して明示的に共有する。報告用の保存は地域・目的・出発時間帯・結果・
  フィード識別と、重複防止のための内部所有者・ダイジェストだけ。正確な停留所・外出日・旅程全体は保存しない。
  担当者に渡すのは抑制済み集計だけで、所有者や個別の報告は渡さない。
- **目的：** `hospital`、`shopping`、`office`、`leisure`、`other`、`unspecified`（回答しない）。任意で、確認・翌日計算・個人用保存で保持し、
  経路計算には影響しない。目的のない従来入力も有効。目的を選んだだけでは共有しない。
- **架空のセット：** `fictional/checks.json`。`scripts/make_fictional_checks.py` が作る（120件、seed 20261125）。各件は
  `{"check_id", "fictional": true, "area", "purpose", "outing"}` で、外出はふつうの R2 の形。データの層（`load_fictional_checks`）は、架空の印のない件を受けつけない。
- **エンジン：** `src/lwd/engine/groups.py` の `group_checks(rows, by=("area",), k=5)`。返すのは、ラベル、`by`、`k`、見せるまとまり（判定の数と結果ごとの数）、
  `hidden_groups`、`shown_checks`。
- **コマンド：** 英語版のとおり。従来どおり生成サンプルを扱い、住民の報告は認証つき画面の流れで扱う。

## 住民の報告と集計（D-58）

1. **Share with planner** は計算と **Save to my outings** から分離し、粗い項目、表示閾値、時刻表を確認する。
   送信には住民セッション・CSRF・変更されていない署名済み入力が必要で、結果は申告値でなくサーバーで再計算する。
2. 目的は住民の選択で、行き先から推定しない。地域は6地域の明示的な出発停留所対応表を使い、対応がなければ未割当。
   朝は10時前、昼は13:59まで、午後は17:59まで、夜は18時から。3種類の結果を共有でき、不明を失敗に変えない。
3. 同じアカウント・同じ入力・同じフィードの再送は件数を増やさない。報告は個人用保存から分離し、確認・計算・保存・AIへの質問だけでは作らない。
   担当者の閲覧は表を作成・移行せず、報告表がなければ空のデータとして扱う。
4. **Area patterns** は共有判定を既定とし、120件のサンプルへ切り替えられる。報告は選択したフィードに限定し、異なる版やサンプルと混ぜない。
   再読込で新しい報告が反映される。5件未満の群を隠し、非表示は群数だけ、合計は表示群だけとする。JSON・AIにも同じ抑制済み集計を渡す。
   これは表示規則で、匿名性や需要の代表性を証明するものではない。
5. 市の窓口には送信しない。認証つきローカル授業版の流れは、未決のODPT公開版の保存しない報告プレビューとは別である。
   参照外出16件での比較・候補順位・生成サンプルファイルには追加しない。

## 生成サンプルのしくみ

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

担当者画面の見た目、AI説明の採点（P2）、共有入力を時刻表比較に加えること、ODPT公開版のプレビュー・年代案（D-31、D-34）。
検証は目的の制約、明示共有、再送の重複防止、役割・CSRF、フィード分離、4件と5件での抑制、HTML・JSON・AIへの非表示データ非公開、
個人保存・参照基準・サンプルの不変を含む。

## 経緯

新しい順。過去の項目は書き換えない。

### 2026-12-02 12:16:28.133（Boston）— 目的と明示的な住民報告を追加（D-58）

- **依頼：** Alex は、担当者の画面に目的の集計が既にあるため、住民の目的選択と、その入力を担当者へつなぐ報告・集計を求めた。
- **検討：** 個人の保存を自動公開する、生成サンプルと混ぜる、または粗い項目だけの明示報告を独立して集計する。
- **Alex が指示した選択：** 上記の別操作、任意目的、既知の地域対応、重複防止、フィード識別、k=5。Taka の確認は未記録のため共同台帳の
  D-58 は未決。実装の指示であり、人の検証完了の主張ではない。
- **本文変更：** 2つの出所を分け、目的・報告の契約と、個人履歴・固定比較・ODPT公開案との境界を追加。

### 2026-11-25 11:10 — 単位を作った。架空のセット、k = 5（D-48）

- **問い：** 架空の判定をどこから持ってくるか。どうまとめるか。[k] はいくつか。
- **考えたこと：** デモのアカウントの保存した外出（少なすぎ、画面に縛られる）。手で書いた一覧。決まった規則で作るセット。3つを一度にまとめる（ほとんどの
  まとまりが小さすぎる）か、1つずつ（求めれば組み合わせ）か。k は 3、5、10。
- **決めたこと（Claude Code の提案。11/25 に Taka が「k は5を提案」を含む順番を承認。Alex は記録なし）：** 決まった seed で 120件を作り、手順をファイルに書く。
  既定は1つずつ、`--by` を重ねれば組み合わせ。k = 5。隠したまとまりは数だけ出す。
- **本文の変更：** 本文すべて（新しい単位）。テストは先に失敗を確かめた（import のエラー）。
