# Plan

When we build what, and who does what. What we build is in [build-brief.md](build-brief.md). This plan changes as
we go. Hours are estimates. English first, Japanese below. If the two differ, fix both.

The overall order is: class midpoint (around Nov 19), class final (around Dec 3), ODPT submission (Jan 11, 09:59
Boston time). We do most of the work together in the meetings. Meetings end by 18:00. Dec 11 is off.

## Until the class final (around Dec 3)

| When | What we do together | Requirements | Taka's homework | Alex's homework |
|---|---|---|---|---|
| **Nov 13, 15:30–17:00** | Check one outing by hand; result format; route data import; outward journey check | R5 (first case), R2 (input format), R4 (format), **R1**, R3 (outward) | None | None |
| **Nov 18, 16:00–17:30** | Return journey check; comparison with hand-checked results; midpoint demo plan | **R3**, R5, R7 | None | Prepare the midpoint demo, 1h |
| **Around Nov 19** | **Class midpoint**: one or two outings end to end on real timetable data | R1–R5, R7 | — | — |
| **Nov 20, 3h (start to confirm)** | Midpoint feedback; all five outings; result card; test outing set | **R5**, R4, R7 | None | Continue the screens, 3h |
| **Nov 27, 10:00–12:00** | Scenario comparison; screens; user test preparation | **R6**, R2 (input screen), R4, R7 | Fixes, 2h; help with user tests, 1h (optional) | User tests, 1.5h; README, 1h; final presentation, 1.5h |
| **Around Dec 3** | **Class final** | R1–R7 (R8 to decide) | — | — |
| **Subtotal** | **8h** | | **3h** | **8h** |

**R8** (plain-language explanation) has no meeting yet. Either add about 30 minutes on Nov 27, or treat it as a
stretch goal for the class version. If Nov 27 runs short, give R6 priority over the screens: comparing journeys
helped and harmed is the strength the professors pointed out.

## After the class final (rough estimate)

| Stage | What we do together | Taka's homework | Alex's homework |
|---|---|---|---|
| **Decide the ODPT scope** | About 3h: review the class version and agree what to build | None | None |
| **Build the ODPT version** | About 6h: Anna-car, ride logs, public version without login | Check the ride logs, 2h | None |
| **Finish and submit** | About 6h: finish the screens, collect video material, final check | Polish the screens, 2h; description and data list, 2h; submit, 0.5h | Video and PDF, 4h; final check, 0.5h |
| **Subtotal** | **About 15h** | **About 6.5h** | **About 4.5h** |

## Total

| | Meetings | Homework | Total |
|---|---|---|---|
| **Taka** | About 23h | About 9.5h | About 32.5h |
| **Alex** | About 23h | About 12.5h | About 35.5h |

**Each meeting:** the first 15 minutes set what we will build and what "done" means. In the main session, one person
operates the AI and the other checks the work, switching halfway. The last 15 minutes check what works and set the
next small tasks.

**Main areas:** Taka takes data, the engine, comparison, fixes, and the ODPT features and public release. Alex takes
the screen foundation, design decisions, presentations and documents.

## Ready for the midpoint demo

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

## Still to confirm

- The exact midpoint and final dates.
- The start time for 3-hour meetings, which must end by 18:00.
- Whether we can both meet on Dec 25 and Jan 1.
- ODPT build time will probably be tight. On Dec 4, we can decide whether to add work sessions or narrow the scope.
- Whether the repository must be public for the class. At the end, we publish a clean copy rather than making this
  one public, because removed files stay in the git history.

---

# 計画

いつ何を作り、誰が何をするか。何を作るかは [build-brief.md](build-brief.md) にあります。この計画は進めながら
変えます。時間は見積もりです。英語が先、日本語が後です。食い違いがあれば両方を直します。

全体は、授業の中間（11/19ごろ）、授業の最終（12/3ごろ）、ODPT の応募（1/11 09:59 ボストン）の順です。作業の大半は
定例で一緒に進めます。定例は18時までに終えます。12/11 は休みです。

## 授業の最終（12/3ごろ）まで

| いつ | 2人でやること | 要件 | Taka の宿題 | Alex の宿題 |
|---|---|---|---|---|
| **11/13 15:30〜17:00** | 1件を手で確認、判定結果の形、路線の読み込み、行きの判定 | R5（1件目）、R2（入力の形）、R4（形）、**R1**、R3（行き） | なし | なし |
| **11/18 16:00〜17:30** | 帰りの判定、手で確認した結果との照合、中間の実演の計画 | **R3**、R5、R7 | なし | 中間の実演の準備 1h |
| **11/19ごろ** | **授業の中間**：本物の時刻表で1〜2件を通しで動かす | R1〜R5、R7 | — | — |
| **11/20、3h（開始時刻は要確認）** | 中間の指摘の反映、5件の照合、結果カード、テスト用の外出セット | **R5**、R4、R7 | なし | 画面の続き 3h |
| **11/27 10:00〜12:00** | シナリオ比較、画面、ユーザーテストの準備 | **R6**、R2（入力画面）、R4、R7 | 修正 2h、ユーザーテストの協力 1h（任意） | ユーザーテスト 1.5h、README 1h、最終発表 1.5h |
| **12/3ごろ** | **授業の最終** | R1〜R7（R8 は未定） | — | — |
| **小計** | **8h** | | **3h** | **8h** |

**R8**（平易な説明）を入れる定例がまだありません。11/27 に30分ほど足すか、授業版では余裕があれば扱いにするか。
11/27 の時間が足りなければ、画面より R6 を優先します。助かる移動と困る移動の比較は、教授が強みと言った点です。

## 授業の最終の後（概算）

| 段階 | 2人でやること | Taka の宿題 | Alex の宿題 |
|---|---|---|---|
| **ODPT 版の範囲を決める** | 約3h：授業版を振り返り、作るものを決める | なし | なし |
| **ODPT 版を作る** | 約6h：あんなカー、乗車記録、ログインなしの公開版 | 乗車記録の確認 2h | なし |
| **仕上げと応募** | 約6h：画面の仕上げ、動画の素材、最終確認 | 画面の磨き込み 2h、説明文とデータ一覧 2h、提出 0.5h | 動画と PDF 4h、最終確認 0.5h |
| **小計** | **約15h** | **約6.5h** | **約4.5h** |

## 合計

| | 定例 | 宿題 | 合計 |
|---|---|---|---|
| **Taka** | 約23h | 約9.5h | 約32.5h |
| **Alex** | 約23h | 約12.5h | 約35.5h |

**定例の進め方：** 最初の15分で、今日作るものと完了の条件を決めます。本編は1人が AI を操作し、もう1人が確認して、
途中で交代します。最後の15分で、動くものを確かめ、次の小さな作業を決めます。

**主な範囲：** Taka はデータ、エンジン、比較、修正、ODPT の機能追加と公開を持ちます。Alex は画面の土台、設計判断、
発表、資料を持ちます。

## 中間の実演で見せるもの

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

## まだ確認が要ること

- 中間と最終の正確な日付。
- 3時間の定例の開始時刻（18時までに終える必要がある）。
- 12/25 と 1/1 に2人とも集まれるか。
- ODPT 版は時間が足りない可能性が高い。12/4 に、作業枠を足すか範囲を絞るかを決める。
- 授業でレポジトリの公開が必要か。最後は、このレポジトリを公開にせず、きれいな写しを公開する
  （消したファイルも git の履歴に残るため）。
