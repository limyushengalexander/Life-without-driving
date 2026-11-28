# Midpoint reference outings (R5)

Five documented reference outings for the November 19 prototype. They are development references, not a
held-out evaluation set. Each file's `reference_check` records how it was checked and whether a person has
confirmed it; the current state is in [plan.md](../plan.md#current-status).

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

**Added cases (tc-001 to tc-011).** tc-001 (the first transfer case, hand-checked Nov 24) is tested in
`tests/test_transfers.py`; tc-002 to tc-011 (added Nov 25) in `tests/test_added_outings.py`. Each file's `about`
says what it tests and `reference_check.reasoning` gives the PDF reading: a holiday, an appointment too early, over
budget, transfers both ways, a bus calling at the same stop twice, the MS, a weekday-only trip on a Saturday, the
last bus gone, walking at both ends, and no direct bus. With hc-001 to hc-005 that is 16 cases; Alex's 5 held-out
cases (D-21) are kept separately. Taka checked every row of hc-003 to hc-005 and tc-002 to tc-004 on Nov 25
(`recorded`). On Nov 25, tc-005 to tc-011 were initially marked `spot_checked`, not `recorded`: Claude Code
compared every row with the PDFs and Taka checked two deciding rows. Subsequent individual human reviews are
recorded in each case's `reference_check`; earlier review notes are preserved in `review_history` when updated.
Current review totals are in [plan.md](../plan.md#current-status).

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

### 2026-11-27 16:16:00.139 — Alex confirms the full tc-011 review (R5)

- **Evidence:** Alex replied "match" to the tc-011 checklist of full stop lists for KS, LL, RL and both MS
  directions, the no-transfer condition and the missing direct outward journey.
- **Recorded:** tc-011 is human-confirmed by Alex; the prior review is retained in `review_history`. The two MS
  source references were added to reflect the complete four-route check. Inputs and expected values are unchanged.
  This confirmation applies only to tc-011; the earlier six confirmations retain their own timestamps.
- **Body changes:** none.

### 2026-11-27 16:13:35.004 — Alex confirms the full tc-010 review (R5)

- **Evidence:** Alex replied "match" to the tc-010 checklist covering weekday service, both walking allowances,
  MS outward and RL2 return rows, activity/ready/home arithmetic, competing departures and standard fares.
- **Recorded:** tc-010 is human-confirmed by Alex; the prior review is preserved in `review_history`.
  Inputs and expected values are unchanged. This confirmation applies only to tc-010.
- **Body changes:** none.

### 2026-11-27 16:11:19.257 — Alex confirms the full tc-009 review (R5)

- **Evidence:** Alex replied "match" to the tc-009 checklist covering weekday service, outward alternatives,
  activity arithmetic, the last buses that return to Annaka Station and the later RL3 terminating at Haraichi Danchi.
- **Recorded:** tc-009 is human-confirmed by Alex, including the missing return; the previous review is retained
  in `review_history`. Inputs and expected values are unchanged. This confirmation applies only to tc-009.
- **Body changes:** none.

### 2026-11-27 16:09:02.352 — Alex confirms the full tc-008 review (R5)

- **Evidence:** Alex replied "match" to the tc-008 checklist covering Saturday colours and excluded services,
  the partial MS3 origin, both journey legs, activity/deadline arithmetic, the earlier return and fares.
- **Recorded:** tc-008 is human-confirmed by Alex; its Nov 25 review is preserved in `review_history`.
  Inputs and expected values are unchanged. This confirmation applies only to tc-008.
- **Body changes:** none.

### 2026-11-27 16:06:51.841 — Alex confirms the full tc-007 review (R5)

- **Evidence:** Alex replied "match" to the tc-007 checklist covering Friday service, outward and return times,
  the 45-minute activity, home deadline, earlier/later buses and standard cash/day-pass fares.
- **Recorded:** tc-007 is human-confirmed by Alex, with its previous review retained in `review_history`.
  Inputs and expected values are unchanged; this confirmation applies only to tc-007.
- **Body changes:** none.

### 2026-11-27 16:01:11.000 — Alex confirms the full tc-006 review (R5)

- **Evidence:** Alex replied "match" to the tc-006 checklist: service day, both directions and repeated hospital
  calls, appointment and deadline arithmetic, earlier/later alternatives and the cash/day-pass comparison.
- **Recorded:** tc-006 is human-confirmed by Alex; its previous review is retained in `review_history`.
  Inputs and expected values are unchanged. This confirmation applies only to tc-006.
- **Body changes:** none.

### 2026-11-27 15:56:08.361 — Alex confirms the full tc-005 review (R5)

- **Evidence:** Alex replied "match" to the tc-005 source-based worksheet covering the four bus legs, service
  day, waits, activity/deadline arithmetic, repeated station calls, earlier/later alternatives and fares.
- **Recorded:** tc-005's human confirmation is `recorded`, reviewer Alex; the Nov 25 AI comparison and Taka's
  spot-check note are preserved in `review_history`. Inputs and expected values are unchanged. This reply applies
  only to tc-005, not to the other six cases in the worksheet.
- **Body changes:** clarified how successive individual reviews retain the earlier review method.

### 2026-11-27 15:27 — Held-out cases checked and run for the first time (Taka, at the meeting)

- **Question:** are the expected values of ax-001 to ax-005 right, and does the engine agree on its first run?
- **Considered:** Taka checked each case against the PDFs on a sheet (15:26, "check held out 5は確認済み"). Taka
  pointed out (15:23) that no PDF or web page states an end date: 2027-03-31 is only in the GTFS data
  (`feed_info.txt`, `calendar.txt`), so ax-004 and ax-005 test the edge of the period the data declare, not a
  published timetable end.
- **Decided:** the review is recorded in `heldout/manifest.json`, not in the case files, so their hashes still
  prove the expectations were not changed. The manifest's hashes are of CRLF files (Windows checkout); the content
  was verified unchanged. First run at 15:27: all five match (ax-001 fails by one minute for the last bus; ax-002
  and ax-004 work with home exactly at 19:02; ax-003 works with the 2-minute transfer and returns home 11:05, the
  same return the sheet gave; ax-005 is unknown). Noted, not corrected: ax-003's first source entry repeats
  ax-001's KS columns.
- **Body changes:** none.

### 2026-11-25 16:48 — hc-003 to hc-005 and tc-002 to tc-004 checked by Taka

- **Question:** did the rows Taka checked on the sheet (dates, notices, the timetable page and every time up to
  tc-004) match?
- **Decided:** all matched (Taka, 16:48, "全部合ってた"). The six files say `recorded`, with what was checked in
  `reference_check.check_note`; the test now expects `recorded` for hc-001 to hc-005.
- **Body changes:** one sentence in the paragraph on added cases.

### 2026-11-25 16:47 — Spot check for tc-005 to tc-011 (Claude Code, asked by Taka)

- **Question:** Taka checked the sheet up to tc-004 and asked Claude Code to check the rest ("あなたができないの？",
  16:44).
- **Considered:** (A) Claude Code compares every row and Taka checks two deciding rows; (B) record only the AI
  re-reading and leave the human check pending.
- **Decided:** A (Taka, 16:47, "Aを確認した"). Claude Code compared every time with the PDF text layer and the
  Saturday colours with page images: all matched. Taka confirmed the MS 7:00 (21627) is orange (tc-008) and the RL
  18:35 (21626) ends at 原市団地 (tc-009). The seven files say `spot_checked`, not `recorded`, because a person did
  not see every row.
- **Body changes:** one sentence in the paragraph on added cases.

### 2026-11-25 11:31 — Cases tc-002 to tc-011 added (Claude Code, asked by Taka)

- **Question:** Taka asked for the cases to be made now ("15件なんてすぐできるんじゃないの？", 09:29) and for Tier 3
  ([N] = 20–30) by Nov 27.
- **Considered:** cases that repeat hc-001 to hc-005, or cases that each test a result or rule not yet covered.
- **Decided:** ten new cases, each for one uncovered result or rule, read from the city's PDFs (orange cells from
  the page images) before running the engine; all ten matched the engine on the first run. Human check pending.
  The 5 held-out cases stay with Alex (D-21): a case seen by the side that builds the engine is not held out.
- **Body changes:** the paragraph on added cases.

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
各ファイルの `reference_check` に、どう確かめたか、人が確認したかを記録します。今の状態は [plan.md](../plan.md#今の状態) にあります。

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

**足したケース（tc-001〜tc-011）。** tc-001（最初の乗り換えのケース、11/24 に手で確認）は `tests/test_transfers.py`、tc-002〜tc-011（11/25 に足した）は
`tests/test_added_outings.py` で確かめる。各ファイルの `about` に何を確かめるか、`reference_check.reasoning` に PDF の読み方を書いた：祝日、早すぎる予約、
予算オーバー、行き帰りとも乗り換え、同じ停留所に2回止まる便、MS、平日だけの便と土曜、最終便のあと、両端の徒歩、直通がない。hc-001〜hc-005 と合わせて16件。
Alex の未見の5件（D-21）は別に持つ。hc-003〜hc-005 と tc-002〜tc-004 は Taka が 11/25 に全行を確かめた（`recorded`）。tc-005〜tc-011 は11/25時点では `spot_checked`：Claude Code が全行を PDF と照らし、Taka が結論を決める2行を確かめた。その後の個別の人の確認は各ケースの `reference_check` に記録し、更新時には以前の記録を `review_history` に残す。現在の件数はREADMEに記載する。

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

### 2026-11-27 16:16:00.139 — Alexがtc-011の全体確認を承認（R5）

- **根拠：** KS・LL・RL・MS両方向の全停留所、乗換禁止の条件、直通の行きがないというtc-011の問いにAlexが「match」と回答した。
- **記録：** tc-011を確認者Alexの人の確認済みとし、以前の確認を`review_history`に保存した。4路線を確認した根拠としてMS両方向の出典を追加した。入力と期待値は変更していない。この確認はtc-011だけに適用し、先の6件の確認日時はそれぞれ保持した。
- **本文の変更：** なし。

### 2026-11-27 16:13:35.004 — Alexがtc-010の全体確認を承認（R5）

- **根拠：** 平日の運行、両端の徒歩、行きのMSと帰りのRL2の行、用事・乗車準備・帰宅時刻の計算、他の便と通常運賃を含むtc-010の問いにAlexが「match」と回答した。
- **記録：** tc-010を確認者Alexの人の確認済みとし、以前の確認を`review_history`に保存した。入力と期待値は変更せず、この確認はtc-010だけに適用した。
- **本文の変更：** なし。

### 2026-11-27 16:11:19.257 — Alexがtc-009の全体確認を承認（R5）

- **根拠：** 平日の運行、行きの候補、用事の計算、安中駅へ帰れる最終便と原市団地止まりの遅いRL3便を含むtc-009の問いにAlexが「match」と回答した。
- **記録：** 帰りなしという結果を含め、tc-009を確認者Alexの人の確認済みとした。以前の確認を`review_history`に保存し、入力と期待値は変更していない。この確認はtc-009だけに適用した。
- **本文の変更：** なし。

### 2026-11-27 16:09:02.352 — Alexがtc-008の全体確認を承認（R5）

- **根拠：** 土曜運休の色と除外便、MS3の始発地、往復時刻、用事と帰宅期限の計算、直前の帰り便と運賃を含むtc-008の問いにAlexが「match」と回答した。
- **記録：** tc-008を確認者Alexの人の確認済みとし、11/25の確認を`review_history`に保存した。入力と期待値は変更せず、この確認はtc-008だけに適用した。
- **本文の変更：** なし。

### 2026-11-27 16:06:51.841 — Alexがtc-007の全体確認を承認（R5）

- **根拠：** 金曜日の運行、往復時刻、45分の用事、帰宅期限、前後の便と通常運賃・1日券を含むtc-007の問いにAlexが「match」と回答した。
- **記録：** tc-007を確認者Alexの人の確認済みとし、以前の確認を`review_history`に保存した。入力と期待値は変更せず、この確認はtc-007だけに適用した。
- **本文の変更：** なし。

### 2026-11-27 16:01:11.000 — Alexがtc-006の全体確認を承認（R5）

- **根拠：** tc-006の運行日、往復の時刻、病院への複数回の停車、予約と帰宅期限の計算、前後の候補と運賃の確認にAlexが「match」と回答した。
- **記録：** tc-006を確認者Alexの人の確認済みとし、以前の記録を`review_history`に残した。入力と期待値は変更せず、この確認をtc-006だけに適用した。
- **本文の変更：** なし。

### 2026-11-27 15:56:08.361 — Alexがtc-005の全体確認を承認（R5）

- **根拠：** バス4区間、運行日、待ち時間、用事と帰宅期限の計算、同じ停留所への複数回の停車、前後の代替便と運賃を
  含むtc-005の原典照合の問いに、Alexが「match」と回答した。
- **記録：** tc-005を確認者Alexの`recorded`とし、11/25のAI照合とTakaの抜き取り確認の記録を`review_history`に保存した。
  入力と期待値は変更していない。この返答はtc-005だけに適用し、残る6件には広げない。
- **本文の変更：** 個別の追加確認で以前の確認方法を保持する手順を明記した。

### 2026-11-27 15:27 — 未見のケースを確認し、初めて回した（Taka、定例で）

- **問い：** ax-001〜ax-005 の期待値は正しいか。初めて回したエンジンは一致するか。
- **考えたこと：** Taka がシートで各ケースを PDF と照らした（15:26、「check held out 5は確認済み」）。Taka の指摘（15:23）：終わりの日はどの PDF にもページにも書いていない。2027-03-31 は GTFS データ（`feed_info.txt`、`calendar.txt`）にだけある。したがって ax-004 と ax-005 は、データが宣言した期間の境目を試すもので、告知された時刻表の終わりを確かめるものではない。
- **決めたこと：** 確認はケースのファイルではなく `heldout/manifest.json` に記録した。ファイルのハッシュで、期待値を変えていないことを示し続けるため。manifest のハッシュは CRLF のファイル（Windows で取り出したもの）のもので、中身が変わっていないことは確かめた。15:27 に初めて回し、5件すべて一致した（ax-001 は最終便に1分遅れて行けない。ax-002 と ax-004 は 19:02 ちょうどに帰宅して行ける。ax-003 は2分の乗り換えで行け、帰りはシートの例と同じ便で 11:05 帰宅。ax-005 は判断できない）。気づいたが直していない点：ax-003 の出典の1つめが ax-001 の KS の列を写している。
- **本文の変更：** なし。

### 2026-11-25 16:48 — hc-003〜hc-005 と tc-002〜tc-004 を Taka が確認

- **問い：** Taka がシートで確かめた行（日付、運休の注記、時刻表のページ、tc-004 までのすべての時刻）は合っていたか。
- **決めたこと：** すべて一致（Taka、16:48、「全部合ってた」）。6件のファイルは `recorded` とし、何を確かめたかを `reference_check.check_note` に書いた。テストは hc-001〜hc-005 がすべて `recorded` であることを確かめる。
- **本文の変更：** 足したケースの段落に1文。

### 2026-11-25 16:47 — tc-005〜tc-011 の抜き取り確認（Claude Code、Taka の依頼）

- **問い：** Taka はシートを tc-004 まで確かめ、残りを Claude Code に頼んだ（「あなたができないの？」、16:44）。
- **考えたこと：** （A）Claude Code が全行を照らし、Taka が結論を決める2行を確かめる。（B）AI の読み直しだけを記録し、人の確認は未のままにする。
- **決めたこと：** A（Taka、16:47、「Aを確認した」）。Claude Code は時刻を PDF の文字データと、土曜の色をページの画像と照らし、すべて一致した。
  Taka は MS 7:00（21627）がオレンジ色であること（tc-008）と、RL 18:35（21626）が原市団地で終わること（tc-009）を確かめた。
  人がすべての行を見たわけではないので、7件のファイルは `recorded` ではなく `spot_checked` とした。
- **本文の変更：** 足したケースの段落に1文。

### 2026-11-25 11:31 — tc-002〜tc-011 を足した（Claude Code、Taka の依頼）

- **問い：** Taka が今すぐケースを作るよう求めた（「15件なんてすぐできるんじゃないの？」、09:29）。Tier 3（[N] = 20〜30）は 11/27 まで。
- **考えたこと：** hc-001〜hc-005 と同じことを確かめるケースか、まだ確かめていない結果や決まりを1つずつ確かめるケースか。
- **決めたこと：** まだ確かめていない結果や決まりを1つずつ確かめる10件。エンジンを動かす前に市の PDF から読んだ（オレンジはページの画像で確かめた）。10件とも最初の
  実行でエンジンと一致。人の確認は未。未見の5件は Alex が持つ（D-21）。エンジンを作る側が見たケースは未見にならない。
- **本文の変更：** 足したケースの段落。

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

## Held-out preparation protocol (D-21)

Keep `heldout/ax-001.json` through `ax-005.json` separate from development `outings/` and baseline preparation.
Review each expected value against its linked official PDF row/column before the first engine run. The manifest
records file hashes; preserve the original expectation and a reason for any later correction. The five cases
cover a one-minute last-bus miss, exact walking/deadline equality, a transfer/appointment witness, the last valid
feed day and the day after. PDF revision dates and feed validity dates are distinct evidence. No maximum-walking
feature is implied: the walking cases use D-08’s supplied durations. For the transfer case, the expected subset
uses a feasible return witness rather than claiming a fully ranked hand-check of all return alternatives.
Current preparation/review/run status is in README.

### 未見のケースの手順（D-21）

`heldout/`の5件は開発用`outings/`から分け、初回実行前にPDFの行・列と期待値を人が確認します。
manifestのハッシュで元の期待値を残し、修正時は理由も記録します。最終便、徒歩の時間、乗り換えと予約、有効期限の最終日と翌日を扱います。
徒歩上限の新機能は仮定しません。乗り換えの帰りは実行可能な例で、すべての候補の順位を手で確かめたとは主張しません。状態はREADMEに記載します。

## Human review worksheet: tc-005–tc-011 / 人による確認表

Use this worksheet to check the original sources yourself. The values below are the existing expected values, not new engine output. Confirm each source row, service restriction, calculation and expected result; report a discrepancy instead of approving an unchecked item. Review confirmations belong in the case records and README only after the reviewer responds.

この表は原典を人が照合するためのものです。以下は既存の期待値で、新しいエンジン出力ではありません。出典の各行、運行条件、計算、結果を確認し、違いがあれば記録します。確認前に承認済みとは扱いません。

### Shared sources and assumptions / 共通の出典と前提

- **KS**: [North Shuttle / 北シャトル (21624, page 1)](https://www.city.annaka.lg.jp/uploaded/attachment/21624.pdf)
- **LL**: [South Loop, hospital first / 南ループ・病院先回り (21625, page 1)](https://www.city.annaka.lg.jp/uploaded/attachment/21625.pdf)
- **RL**: [South Loop, Isobe first / 南ループ・磯部先回り (21626, page 1)](https://www.city.annaka.lg.jp/uploaded/attachment/21626.pdf)
- **MS to Annaka**: [Matsuida–Annaka Shuttle, towards Annaka / 安中駅方面 (21627, page 1)](https://www.city.annaka.lg.jp/uploaded/attachment/21627.pdf)
- **MS to Matsuida**: [Matsuida–Annaka Shuttle, towards Matsuida / 松井田庁舎方面 (21628, page 1)](https://www.city.annaka.lg.jp/uploaded/attachment/21628.pdf)
- **Fare / 運賃:** [official fare and pass page / 公式案内](https://www.city.annaka.lg.jp/page/2441.html): standard adult fare 300 yen per boarding; one-day pass 500 yen. Use the standard fare assumptions in the case, without assuming discount eligibility. / 通常の大人運賃と1日券を確認し、割引資格は仮定しない。
- **Date / 日付:** all times are Japan local time. Check the weekday and the timetable notice excluding Sundays, Japanese holidays and Dec 30–Jan 3; orange cells do not run on Saturdays. All seven dates fall within the audited GTFS-declared period (2026-05-15–2027-03-31), which is feed metadata, not a PDF expiry date. / 時刻は日本時間。曜日・運休日・土曜運休の色を確認。有効期間はGTFSの宣言で、PDFの期限ではない。
- **Model assumptions / モデルの前提:** walking minutes are supplied inputs; they are not measured routes. At Annaka Station the case uses a same-stop transfer with a 2-minute minimum. If a bus calls twice and both choices give the same destination arrival, D-40 chooses the later boarding. Check these as stated assumptions, not proof of actual travel conditions. / 徒歩は入力値、安中駅の同一停留所での乗換余裕は2分。同じ便の2回の乗車候補が同じ到着になる場合は遅い乗車を選ぶ。実際の移動条件を保証するものではない。

### tc-005

| Input / 入力 | Value / 値 |
|---|---|
| Date / 日付 | 2026-11-26 (Thursday) |
| Origin → destination / 出発地→目的地 | 秋間公民館前 → 磯部温泉 |
| Earliest leave home / 最も早い出発 | 08:30 |
| Home deadline / 帰宅期限 | 15:00 |
| Activity / 用事 | 120 minutes; appointment / 予約 none / なし |
| Walking each way / 各方向の徒歩 | home / 自宅 0 min; destination / 目的地 0 min |
| Transfers allowed each way / 各方向の乗換上限 | 1 |

**Expected / 期待値:** `works_by_timetable` / `ok`.

| Stage / 段階 | Existing expected values / 既存の期待値 |
|---|---|
| outward / 行き | 09:22 → 11:03 |
| activity / 用事 | 11:03–13:03 |
| return / 帰り | 13:06 → 14:24; home / 帰宅 14:24 |
| Fare / 運賃 | outward / 行き 600 yen; return / 帰り 600 yen; total / 合計 1200 yen; pass / 1日券 500 yen (cheaper / より安い) |

**Read and calculate / 読み取りと計算:**

1. KS 21624: in the column starting at 安中榛名駅 09:15, find 秋間公民館前 09:22 and the first 安中駅 09:38. The preceding origin time 08:02 is before the earliest departure 08:30.
2. LL 21625: the 安中駅 10:40 column gives 磯部温泉 11:03. LL 09:30 and RL 09:35 have already left at 09:38; RL 10:45 reaches 磯部温泉 11:06, later than LL. The next KS from the origin, 10:32, reaches the station 10:48 and misses both 10:40/10:45 departures.
3. RL 21626: use the column whose first 安中駅 departure is 12:40 (second station call 12:45). Find 磯部温泉 13:06 and the final 安中駅 13:33.
4. KS 21624: use the column starting 安中榛名駅 13:35. The station appears at 13:58 and 14:10 before 秋間公民館前 14:24. Both boardings reach the same destination time; D-40 selects the later boarding, 14:10.
5. Check waits: 09:38→10:40 = 62 minutes; 13:33→14:10 = 37. Both exceed the stated 2-minute same-stop transfer allowance. Activity 11:03 + 120 minutes = 13:03, before the 13:06 return. Home 14:24 ≤ 15:00. Four paid boardings give 600 yen each way, 1,200 yen total; the 500-yen pass is cheaper.
6. Check the next return alternative: LL from 磯部温泉 14:13 arrives 安中駅 14:35; KS 15:08 reaches 秋間公民館前 15:22, after the deadline.

**日本語の確認点：** KSの09:15発列で09:22→09:38、LLの10:40発列で10:40→11:03、RLの最初の安中駅12:40発列で13:06→13:33、KSの13:35発列で安中駅14:10→秋間14:24を確認。帰りのKSは安中駅13:58と14:10を比べ、到着が同じなので遅い乗車を選ぶ。待ち時間62分と37分、用事11:03〜13:03、帰宅14:24、現金往復1,200円と1日券500円を照合。行きの直前・次の便と、帰りの次の候補15:22着も確認する。

### tc-006

| Input / 入力 | Value / 値 |
|---|---|
| Date / 日付 | 2026-12-03 (Thursday) |
| Origin → destination / 出発地→目的地 | 松井田四つ角 → 碓氷病院前 |
| Earliest leave home / 最も早い出発 | 08:30 |
| Home deadline / 帰宅期限 | 13:00 |
| Activity / 用事 | 60 minutes; appointment / 予約 10:00 |
| Walking each way / 各方向の徒歩 | home / 自宅 0 min; destination / 目的地 0 min |
| Transfers allowed each way / 各方向の乗換上限 | 0 |

**Expected / 期待値:** `works_by_timetable` / `ok`.

| Stage / 段階 | Existing expected values / 既存の期待値 |
|---|---|
| outward / 行き | 09:03 → 09:15 |
| activity / 用事 | 10:00–11:00 |
| return / 帰り | 11:46 → 11:57; home / 帰宅 11:57 |
| Fare / 運賃 | outward / 行き 300 yen; return / 帰り 300 yen; total / 合計 600 yen; pass / 1日券 500 yen (cheaper / より安い) |

**Read and calculate / 読み取りと計算:**

1. MS towards Annaka 21627: the 松井田庁舎 09:00 column gives 松井田四つ角 09:03 and two hospital calls, 碓氷病院前 09:15 and 09:17. Use the earlier arrival 09:15. The preceding origin departure 08:03 is before 08:30. The next column starts 09:50, boards at 09:53 and reaches the hospital 10:05, too late for 10:00.
2. The appointment fixes the activity at 10:00–11:00; arrival at 09:15 means waiting, not starting the activity early.
3. MS towards Matsuida 21628: the 安中駅 11:30 column gives hospital calls 11:44 and 11:46, then 松井田四つ角 11:57. Same destination arrival, so select the later boarding 11:46. The 10:40 column calls at 10:54/10:56, before the activity ends.
4. Home 11:57 ≤ 13:00. Two boardings: 300 yen each way, 600 total; the 500-yen pass is cheaper.

**日本語の確認点：** MS安中駅方面の09:00発列で四つ角09:03、病院09:15・09:17を確認し、早い到着09:15を選ぶ。直前の四つ角08:03発は08:30より早すぎる。09:50発の次便は病院10:05で予約に遅れる。用事は予約どおり10:00〜11:00。松井田方面の11:30発列で病院11:44・11:46、四つ角11:57を確認し、同じ到着なので11:46乗車を選ぶ。直前便10:54・10:56は用事終了前。帰宅期限13:00と運賃600円／1日券500円を確認。

### tc-007

| Input / 入力 | Value / 値 |
|---|---|
| Date / 日付 | 2026-12-04 (Friday) |
| Origin → destination / 出発地→目的地 | 安中駅 → 松井田庁舎 |
| Earliest leave home / 最も早い出発 | 09:00 |
| Home deadline / 帰宅期限 | 12:00 |
| Activity / 用事 | 45 minutes; appointment / 予約 none / なし |
| Walking each way / 各方向の徒歩 | home / 自宅 0 min; destination / 目的地 0 min |
| Transfers allowed each way / 各方向の乗換上限 | 0 |

**Expected / 期待値:** `works_by_timetable` / `ok`.

| Stage / 段階 | Existing expected values / 既存の期待値 |
|---|---|
| outward / 行き | 09:00 → 09:35 |
| activity / 用事 | 09:35–10:20 |
| return / 帰り | 10:40 → 11:15; home / 帰宅 11:15 |
| Fare / 運賃 | outward / 行き 300 yen; return / 帰り 300 yen; total / 合計 600 yen; pass / 1日券 500 yen (cheaper / より安い) |

**Read and calculate / 読み取りと計算:**

1. MS towards Matsuida 21628: 安中駅 09:00 → 松井田庁舎 09:35. The earlier 08:25 departure is outside the input window.
2. Activity 09:35 + 45 minutes = 10:20. MS towards Annaka 21627: 松井田庁舎 10:40 → 安中駅 11:15. The preceding 09:50 departure leaves before the activity ends. The following 11:30 departure arrives 12:05, after the deadline.
3. Home 11:15 ≤ 12:00. No transfer or walking. Two boardings: 300 yen each way, 600 total; the 500-yen pass is cheaper.

**日本語の確認点：** MS松井田方面09:00→09:35、用事09:35〜10:20、安中駅方面10:40→11:15を確認。行き08:25は早すぎ、帰り09:50は用事終了前、次の帰り11:30→12:05は期限12:00に遅い。徒歩・乗換なし、現金600円と1日券500円を確認。

### tc-008

| Input / 入力 | Value / 値 |
|---|---|
| Date / 日付 | 2026-12-05 (Saturday) |
| Origin → destination / 出発地→目的地 | 松井田四つ角 → 安中駅 |
| Earliest leave home / 最も早い出発 | 06:30 |
| Home deadline / 帰宅期限 | 12:00 |
| Activity / 用事 | 60 minutes; appointment / 予約 none / なし |
| Walking each way / 各方向の徒歩 | home / 自宅 0 min; destination / 目的地 0 min |
| Transfers allowed each way / 各方向の乗換上限 | 0 |

**Expected / 期待値:** `works_by_timetable` / `ok`.

| Stage / 段階 | Existing expected values / 既存の期待値 |
|---|---|
| outward / 行き | 08:03 → 08:35 |
| activity / 用事 | 08:35–09:35 |
| return / 帰り | 09:50 → 10:17; home / 帰宅 10:17 |
| Fare / 運賃 | outward / 行き 300 yen; return / 帰り 300 yen; total / 合計 600 yen; pass / 1日券 500 yen (cheaper / より安い) |

**Read and calculate / 読み取りと計算:**

1. This is Saturday. Read the orange-cell legend on the PDF image, not just extracted text: orange means no Saturday service.
2. MS towards Annaka 21627: the 松井田庁舎 07:00 column (origin 07:03, station 07:35) is orange and must be excluded. The earlier MS3 partial trip starts at 原市団地 and does not serve the origin. Check that the 08:00 column runs on Saturday: 松井田四つ角 08:03 → 安中駅 08:35.
3. Activity 08:35–09:35. MS towards Matsuida 21628: confirm that the 09:50 column is not orange; 安中駅 09:50 → 松井田四つ角 10:17.
4. Home 10:17 ≤ 12:00. Two boardings: 300 yen each way, 600 total; the 500-yen pass is cheaper.

**日本語の確認点：** 土曜日。画像のオレンジ色は土曜運休という凡例を確認し、MS07:00発列の07:03→07:35を除外。それ以前のMS3は原市団地始発で出発地を通らない。08:00発列の08:03→08:35と帰り09:50→10:17が土曜日に運行する色であることを確認。用事08:35〜09:35、期限12:00、現金600円／1日券500円を確認。

### tc-009

| Input / 入力 | Value / 値 |
|---|---|
| Date / 日付 | 2026-12-02 (Wednesday) |
| Origin → destination / 出発地→目的地 | 安中駅 → 磯部温泉 |
| Earliest leave home / 最も早い出発 | 16:00 |
| Home deadline / 帰宅期限 | 19:30 |
| Activity / 用事 | 120 minutes; appointment / 予約 none / なし |
| Walking each way / 各方向の徒歩 | home / 自宅 0 min; destination / 目的地 0 min |
| Transfers allowed each way / 各方向の乗換上限 | 0 |

**Expected / 期待値:** `no_suitable_journey` / `return_after_last_departure`.

| Stage / 段階 | Existing expected values / 既存の期待値 |
|---|---|
| outward / 行き | 16:10 → 16:33 |
| activity / 用事 | 16:33–18:33 |
| return / 帰り | null / 該当する行程なし |

**Read and calculate / 読み取りと計算:**

1. LL 21625: 安中駅 16:10 → 磯部温泉 16:33. RL 21626 leaves the station at 16:10/16:15 but reaches the destination at 16:36, later.
2. Activity 16:33 + 120 minutes = 18:33. Check the complete destination rows: the last LL return leaves 17:33; the last RL reaching 安中駅 is in the 17:20/17:25 station-departure column: it leaves 磯部温泉 17:46 and arrives 18:13. Both leave before the activity ends.
3. Do not mistake RL3 for a return to the origin: the RL 18:35 column reaches 磯部温泉 18:56, but ends at 原市団地 19:05. Its later rows, including the final 安中駅, are blank. Transfers are not allowed.
4. Expected result: no_suitable_journey / return_after_last_departure. Outward and activity are present; return is null. This claim is limited to the selected fixed-route feed and supplied conditions.

**日本語の確認点：** LL16:10→16:33がRL16:10・16:15→16:36より早い。用事は18:33まで。安中駅に帰れる最終便はLL17:33とRL17:46（18:13着）で、用事終了前。RL18:35発列の温泉18:56は原市団地19:05止まりで、それより下の安中駅の欄が空白なのを確認。乗換禁止なので帰りなし、return_after_last_departure。

### tc-010

| Input / 入力 | Value / 値 |
|---|---|
| Date / 日付 | 2026-12-01 (Tuesday) |
| Origin → destination / 出発地→目的地 | 原市団地 → 安中駅 |
| Earliest leave home / 最も早い出発 | 09:00 |
| Home deadline / 帰宅期限 | 14:00 |
| Activity / 用事 | 60 minutes; appointment / 予約 none / なし |
| Walking each way / 各方向の徒歩 | home / 自宅 10 min; destination / 目的地 5 min |
| Transfers allowed each way / 各方向の乗換上限 | 0 |

**Expected / 期待値:** `works_by_timetable` / `ok`.

| Stage / 段階 | Existing expected values / 既存の期待値 |
|---|---|
| outward / 行き | 09:16 → 09:35; leave home / 自宅発 09:06 |
| activity / 用事 | 09:40–10:40 |
| return / 帰り | 10:45 → 11:15; home / 帰宅 11:25 |
| Fare / 運賃 | outward / 行き 300 yen; return / 帰り 300 yen; total / 合計 600 yen; pass / 1日券 500 yen (cheaper / より安い) |

**Read and calculate / 読み取りと計算:**

1. Leaving home no earlier than 09:00 plus 10 minutes walking means a bus from 原市団地 must leave at 09:10 or later.
2. MS towards Annaka 21627, column starting 松井田庁舎 09:00: 原市団地 09:16 → 安中駅 09:35. Leave home at 09:06. Compare LL 21625 at 09:44→10:15 and RL 21626 at 10:05→10:23, both later arrivals.
3. Walk 5 minutes: activity 09:40–10:40. Walk 5 minutes back: ready at the station exactly 10:45.
4. RL 21626: use the RL2 10:45 column. Its first 安中駅 row is blank; its second 安中駅 row is 10:45. That trip reaches 原市団地 11:15. This is a row-location check, not choosing between two calls by that same trip.
5. Compare MS 21628 at 11:30→11:45 and LL 21625 at 11:50→12:04; both MS 10:40 and LL 10:40 have already left. Walk home 10 minutes: 11:25 ≤ 14:00. Two boardings: 300 yen each way, 600 total; the 500-yen pass is cheaper.

**日本語の確認点：** 09:00以降に家を出て10分歩くため09:10以降の便。MS09:00発列の原市09:16→安中09:35を確認し、出発09:06、5分歩いて用事09:40〜10:40、帰りの停留所10:45を計算。RL2の10:45列は最初の安中駅が空白、2番目が10:45で原市11:15着。MS11:30→11:45、LL11:50→12:04より早く、MS・LLの10:40には乗れない。10分歩いて帰宅11:25、期限14:00、現金600円／1日券500円。

### tc-011

| Input / 入力 | Value / 値 |
|---|---|
| Date / 日付 | 2026-12-03 (Thursday) |
| Origin → destination / 出発地→目的地 | 秋間公民館前 → 磯部温泉 |
| Earliest leave home / 最も早い出発 | 08:30 |
| Home deadline / 帰宅期限 | 15:00 |
| Activity / 用事 | 120 minutes; appointment / 予約 none / なし |
| Walking each way / 各方向の徒歩 | home / 自宅 0 min; destination / 目的地 0 min |
| Transfers allowed each way / 各方向の乗換上限 | 0 |

**Expected / 期待値:** `no_suitable_journey` / `no_outward_trip`.

| Stage / 段階 | Existing expected values / 既存の期待値 |
|---|---|
| outward / 行き | null / 該当する行程なし |
| activity / 用事 | null / 該当する行程なし |
| return / 帰り | null / 該当する行程なし |

**Read and calculate / 読み取りと計算:**

1. Same origin/destination, activity and time window as tc-005, on Thursday Dec 3, but maximum transfers is zero.
2. Check full stop lists, not one bus time: KS 21624 includes 秋間公民館前 but not 磯部温泉. LL 21625 and RL 21626 include 磯部温泉 but not 秋間公民館前. Check both MS directions (21627/21628) as well to exclude a fourth-route direct connection.
3. Therefore no permitted direct outward journey connects the two stops within the four-route feed. Expected result: no_suitable_journey / no_outward_trip; outward, activity and return are all null. Do not interpret this as no possible journey by other transport modes.

**日本語の確認点：** tc-005と同じ出発地・目的地・用事・時間帯で、12/3木曜日、乗換0回。KSには秋間があるが磯部温泉がなく、LL・RLには磯部温泉があるが秋間がないことを全停留所で確認。MS両方向も確認して4路線内の直通を除外。no_outward_tripで行き・用事・帰りはすべてnull。他の交通手段まで否定するものではない。

**Reply format / 返答の例:** “tc-005: I checked the source rows, service day, arithmetic and fare; all match” or name each item that differs or remains unchecked. Confirm cases individually; confirming one case does not confirm the others. / ケースごとに、確認した項目と一致・不一致・未確認を回答してください。1件の確認を他のケースに広げません。
