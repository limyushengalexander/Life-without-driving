# Midpoint reference outings (R5)

Five documented reference outings for the November 19 prototype. They are development references, not a
held-out evaluation set. Each file's `reference_check` records how it was checked and whether a person has
confirmed it; the current state is in the README.

## Inputs and expected results

Input is an outing JSON file in `outings/`. The additive `expected` object records the status, reason code and
relevant times derived from sources before running the engine. `reference_check` records the source, reasoning,
review method, human-confirmation status and exact GTFS snapshot. The engine ignores these review fields.

All clock times are Japan local time. Walking minutes are fictional input assumptions, not measured walking
links. An activity is a modelled visit: neither venue opening hours nor appointment availability is verified.

| Case | Conditions | Independently expected result | How it is checked |
|---|---|---|---|
| hc-001 | Nov 17 weekday; Minorigaoka 3-bangai → Beisia Mall entrance; 60 minutes; leave after 09:00, home by 13:00; no walking | `works_by_timetable / ok`: 09:18 → 09:47; activity 09:47–10:47; return 12:07 → 12:28 | Human check (`about.hand_checked`) |
| hc-002 | Nov 14 Saturday; same stops; 60 minutes; leave after 15:30, home by 20:00; no walking | `no_suitable_journey / return_after_last_departure`: 15:58 → 16:27; activity ends 17:27; no later Saturday bus from the mall | Human check (`about.hand_checked`) |
| hc-003 | Nov 17 weekday; Annaka-Haruna Station → Akima community hall; 30 minutes; leave after 08:50, home by 11:00; 5 minutes walking at each end | `works_by_timetable / ok`: leave home 09:10; 09:15 → 09:22; activity 09:27–09:57; return 10:04 → 10:11; home 10:16 | Codex source review; human confirmation recorded in `reference_check` |
| hc-004 | Nov 22 Sunday; Annaka Station → Beisia Mall entrance; 60 minutes; 09:00–13:00 | `no_suitable_journey / no_service_on_date`; no journey times | Codex source review; human confirmation recorded in `reference_check` |
| hc-005 | Apr 1, 2027; Annaka Station → Beisia Mall entrance; 60 minutes; 09:00–13:00 | `unable_to_determine / date_outside_timetable` for the audited feed ending Mar 31, 2027; no journey times | Codex source review; human confirmation recorded in `reference_check` |

## Sources and independent reasoning

- [Annaka City's KS timetable](https://www.city.annaka.lg.jp/uploaded/attachment/21618.pdf), page 1, says
  **current June 1, 2026**. Its table has the station departure 09:15, Akima community hall outward time 09:22,
  community hall return time 10:04 and station return time 10:11. For hc-003, add the supplied five-minute
  destination walk before and after a 30-minute activity: 09:27–09:57, back at the stop 10:02. The 10:04 return
  therefore fits; five minutes walking home gives 10:16. Earlier published return at that stop is 08:44.
- The same PDF says all services stop on Sundays, public holidays and December 30–January 3. November 22, 2026
  is Sunday. The GTFS service calendar and exceptions must agree for hc-004.
- The [An-bus GTFS feed](https://api.gtfs-data.jp/v2/organizations/annakacity/feeds/annakashi-rosenbus/files/feed.zip)
  is published by Annaka City through the GTFS Data Repository. For hc-005, use the feed's validity end, not an
  assumption about future bus operation: April 1 is outside a snapshot ending March 31. This is an unknown result,
  never evidence that no service will run on April 1.
- The older documentation calls the feed revision March 2, 2026; the independently read PDF says June 1, 2026.
  These labels differ. Record both honestly; agreement on selected rows does not prove that all versions or
  routes are identical.
- Existing `about.hand_checked` text in hc-001/hc-002, including the separately checked walking variant in
  hc-001, is preserved. Creating machine-readable expectations does not constitute another human check.

## Snapshot and verification

Audited snapshot: retrieved **2026-11-19 09:01:05 UTC** (04:01:05 Boston), 85,000 bytes,
SHA256 `9977c46c8d03c473f584535df103977f6c2ee25daa6abfe84307a45eb6b171a5`, feed version
`2026/03/02改正-見える化ver2.6e`, valid **2026-05-15 through 2027-03-31**. The ZIP hash was checked against
the download manifest. Raw `stop_times.txt` agrees with the four hc-003 bus times at sequences 1, 9, 40 and 48
of trip `2平日土曜_09時15分_系統1102`. All three raw calendar records have Sunday disabled, with no November 22
exception. `feed_info.txt` and calendar bounds agree on March 31, 2027 as the last covered day.

Each JSON's `reference_check.feed_snapshot` records the audited feed URL, retrieval timestamp, SHA256, version
and valid dates. Downloaded timetable data remain outside Git. A later download may differ; the reference tests
require the audited hash in the local database and require another source review before changing expectations.

`tests/test_reference_outings.py` checks the five-file inventory and review labels, then compares each engine
result with its source-derived expected fields. It allows additional result metadata but does not learn expected
answers from the engine. Real-data checks skip when the local database is absent. The human checks and the
software test result are separate evidence.

## Decision log

### 2026-11-20 17:13 — Status moved out of the body (D-35)

- **Question:** under the new rule, current status is written only in README.md. What happens to the status in
  this body?
- **Decided:** moved to README.md ("Status by unit"); the body keeps the design. The removed text, kept here
  word for word:

  > Five documented reference outings for the November 19 prototype. **Only hc-001 and hc-002 have recorded human
  > checks.** Codex reviewed the sources for hc-003–005; those three still need human confirmation. These five cases
  > are development references, not a held-out evaluation set, and do not complete the final R5 validation target.
  >
  > **Verification on Nov 19:** all six tests in `tests/test_reference_outings.py` passed against the audited local
  > database (five engine comparisons and one dataset/review-label check). The test file was written before the
  > dataset changes; initial execution was blocked by missing test dependencies. No expected value was copied from
  > an engine result. Passing these tests does not change the three pending human confirmations.
- **Body changes:** status sentences removed or replaced by pointers to README.md and the files' own records.

### 2026-11-19 14:16 — Timetable version labels checked (Claude Code, asked by Taka)

- **Question:** the feed is called the March 2, 2026 revision, but the city's KS PDF says June 1, 2026. Which is
  right?
- **Checked:** the imported feed's `feed_info` says `feed_version` "2026/03/02改正-見える化ver2.6e", valid
  2026-05-15 to 2027-03-31 (feed sha256 9977c46c…). The PDF
  (https://www.city.annaka.lg.jp/uploaded/attachment/21618.pdf, downloaded Nov 19) is one page and says
  "2026年6月1日現在" ("as of June 1, 2026"); its file was last modified June 2, 2026.
- **Result:** the two dates are different kinds of label, not a contradiction: March 2 is when the revision took
  effect (in the feed), June 1 is the date the PDF says it is current as of. Whether anything changed between them is
  not known. The rows checked so far (hc-001, hc-002, and the hc-003 rows read by Codex) agree with the feed.
- **Body changes:** none. When citing, say "feed: 2026-03-02 revision; city PDF: as of 2026-06-01".

### 2026-11-19 — Expand the midpoint references to five

- **Question:** demonstrate five documented outings while keeping review claims accurate.
- **Considered:** preserve the two existing human-checked outings; add a different stop pair with walking, a
  published Sunday service exclusion, and a date outside the feed's coverage. Avoid claiming a newly generated
  test answer is independently checked merely because the engine returns it.
- **Decided:** add hc-003–005 with source-derived expectations and human confirmation explicitly pending. Keep
  these as development references. The final held-out subset remains separate work.
- **Body changes:** case table, provenance and test procedure above.

---

# 中間用の参照外出（R5）

11月19日の試作を確かめるための、記録つきの外出5件です。開発中の参照用であり、未見の評価用セットではありません。
各ファイルの `reference_check` に、どう確かめたか、人が確認したかを記録します。今の状態は README にあります。

## 入力と期待する結果

`outings/` の JSON を入力とします。追加した `expected` は、エンジンを実行する前に出典から求めた結果区分、
理由コード、必要な時刻です。`reference_check` に出典、判断の根拠、確認方法、人の確認状況、GTFS の版を記録します。
エンジンはこれらの確認用の項目を使いません。

時刻はすべて日本時間です。徒歩の分数は架空の入力条件で、実測した歩行経路ではありません。用事も仮定した訪問であり、
施設の開館時間や予約の有無は確認していません。

| ケース | 条件 | 出典から求めた期待する結果 | 確かめ方 |
|---|---|---|---|
| hc-001 | 11/17平日、みのりが丘３番街→ベイシアモール入口、用事60分、09:00以降発・13:00までに帰宅、徒歩なし | 時刻表の上で行ける。09:18→09:47、用事09:47〜10:47、帰り12:07→12:28 | 人の確認（`about.hand_checked`） |
| hc-002 | 11/14土曜、同じ停留所、用事60分、15:30以降発・20:00までに帰宅、徒歩なし | 最終の帰り便に間に合わない。15:58→16:27、用事終了17:27、その後の土曜の帰り便なし | 人の確認（`about.hand_checked`） |
| hc-003 | 11/17平日、安中榛名駅→秋間公民館前、用事30分、08:50以降発・11:00までに帰宅、両端で徒歩5分ずつ | 時刻表の上で行ける。09:10に家を出て09:15→09:22、用事09:27〜09:57、帰り10:04→10:11、帰宅10:16 | Codex が出典を確認。人の確認は `reference_check` に記録 |
| hc-004 | 11/22日曜、安中駅→ベイシアモール入口、用事60分、09:00〜13:00 | 運休日のため適した便なし。経路時刻なし | Codex が出典を確認。人の確認は `reference_check` に記録 |
| hc-005 | 2027/4/1、安中駅→ベイシアモール入口、用事60分、09:00〜13:00 | 確認したデータの有効期限（2027/3/31）外のため判定不能。経路時刻なし | Codex が出典を確認。人の確認は `reference_check` に記録 |

## 出典と判断の根拠

- 英語版のリンク先の市の KS 時刻表1ページは「2026年6月1日現在」です。hc-003 は、駅09:15発、公民館09:22着、
  帰りは公民館10:04発・駅10:11着を使います。徒歩5分を足して用事09:27〜09:57、停留所に10:02に戻り、
  10:04の便に乗れます。駅から徒歩5分で10:16帰宅です。それより前の公民館の帰り便は08:44です。
- 同じ時刻表に日曜・祝日・12/30〜1/3全便運休とあります。2026/11/22は日曜です。hc-004 は GTFS の運行日と例外も照合します。
- hc-005 は、GTFS の有効期限が3/31であることから、4/1を判定不能にします。4/1にバスが走らないという意味ではありません。
- 以前の文書では GTFS の改訂日が2026/3/2とされていますが、市の PDF は2026/6/1です。違いを隠さず、選んだ行が一致しても
  全路線・全版が同じだとは主張しません。
- hc-001とhc-002の `about.hand_checked`、hc-001の別途確認した徒歩版の記録は保持します。期待値の構造化は新たな人の確認ではありません。

## データの版と検証

確認したファイルは2026/11/19 09:01:05 UTC（ボストン04:01:05）取得、85,000バイトです。SHA256は
`9977c46c8d03c473f584535df103977f6c2ee25daa6abfe84307a45eb6b171a5`、版は
`2026/03/02改正-見える化ver2.6e`、有効期間は2026/5/15〜2027/3/31です。ZIPのハッシュは取得記録と一致します。
元の `stop_times.txt` の `2平日土曜_09時15分_系統1102`（停留所順1、9、40、48）はhc-003の4つのバス時刻と一致します。
運行日の3行とも日曜は0で、11/22の追加運行もありません。`feed_info.txt` と運行日の有効期限も一致します。

各 JSON の `reference_check.feed_snapshot` に、URL、取得日時、SHA256、版、有効期間を記録します。
取得した時刻表データは Git に入れません。次回の取得で内容が変わる場合があるため、テストは確認したハッシュのデータを要求します。
期待値を変更する前には、出典をもう一度確認します。

`tests/test_reference_outings.py` は5件の記録と確認状況を調べ、エンジンの結果を出典から求めた期待値と照合します。
追加された結果のメタデータは許容しますが、エンジンの答えを期待値として採用しません。ローカルにデータベースがなければ
実データのテストはスキップします。人の確認とソフトウェアのテスト結果は別の証拠です。

## 経緯

### 2026-11-20 17:13 — 本文から状態の記述を移した（D-35）

- **問い：** 新しい決まりでは、今の状態は README.md にだけ書く。この本文の状態の記述をどうするか。
- **決めたこと：** README.md（「単位ごとの状態」）に移し、本文は設計だけにする。外した文は、ここにそのまま残す：

  > 11月19日の試作を確かめるための、記録つきの外出5件です。**人が確認した記録があるのは hc-001 と hc-002
  > だけです。** hc-003〜005 は Codex が出典を確認し、人による確認は未了です。5件とも開発中の参照用であり、
  > 未見の評価用セットではありません。最終の R5 の検証目標はまだ完了していません。
  >
  > **11/19の検証：** `tests/test_reference_outings.py` の6件が、確認したローカルのデータベースで通りました
  > （エンジンとの照合5件と、記録・確認状況の検査1件）。テストは外出データを変更する前に書きましたが、最初は
  > テスト用ライブラリがなく実行できませんでした。期待値をエンジンの結果から写してはいません。テストが通っても、
  > 3件の人による確認が未了であることは変わりません。
- **本文の変更：** 状態の文を外すか、README.md とファイル自身の記録を指す文にした。

### 2026-11-19 14:16 — 時刻表の版の表記を確かめた（Claude Code、Taka の依頼）

- **問い：** データは2026年3月2日改正と呼ばれているが、市の KS 線の PDF には2026年6月1日とある。どちらが正しいか
- **確かめたこと：** 取り込んだデータの `feed_info` は `feed_version`「2026/03/02改正-見える化ver2.6e」、有効期間 2026-05-15〜
  2027-03-31（sha256 9977c46c…）。PDF（https://www.city.annaka.lg.jp/uploaded/attachment/21618.pdf、11/19 に取得）は1ページで、
  「2026年6月1日現在」とある。ファイルの最終更新は2026年6月2日
- **結果：** 2つの日付は種類が違い、食い違いではない。3/2 は改正が効いた日（データ側）、6/1 は PDF が「現在」とする日。その間に
  何か変わったかはわからない。これまで照らした行（hc-001、hc-002、Codex が読んだ hc-003 の行）はデータと合っている
- **本文の変更：** なし。引くときは「データ：2026/3/2 改正、市の PDF：2026/6/1 現在」と書く

### 2026-11-19 — 中間用の参照ケースを5件に増やす

- **問い：** 確認の状況を正しく伝えながら、記録つきの外出5件を示す。
- **考えたこと：** 既存の人が確認した2件を保ち、別区間と徒歩、明記された日曜運休、データの有効期限外の3件を足す。
  エンジンと同じ答えが出たというだけで、独立した確認ができたとはしない。
- **決めたこと：** hc-003〜005の期待値を出典から求め、人の確認が未了であることを明示する。開発用の参照ケースとし、
  最終用の未見の評価セットは別の作業とする。
- **本文の変更：** 上のケース表、出典と版、検証の手順。
