# Build Brief

What we are building. It changes only when we both agree. When and who is in [plan.md](plan.md).
English first, Japanese below. If the two differ, fix both.

## 1. What the class version must do

| # | Requirement |
|---|---|
| R1 | Import the selected fixed-route services, keeping source, retrieval date and valid service dates. |
| R2 | Accept one outing: start, destination, date, activity time, return deadline, walking and transfer limits. |
| R3 | Check the whole outing in code: outward journey, time at the destination, return journey. |
| R4 | Return one result with its reason: works by the published timetable, no suitable journey, or unable to determine. |
| R5 | Run a documented set of test outings through the same engine. |
| R6 | Apply a hypothetical timetable change and show which outings improve, worsen, stay the same or stay unresolved. |
| R7 | Show the assumptions and data date with every result. |
| R8 | Explain a result in plain language. The result itself still comes from code, and still appears if the AI fails. |

For R2, the engine's input should be a list of destinations, even though the class version uses only one. This
lets the ODPT version add more destinations without rebuilding the engine.

## 2. What it will not do

- Calculate on-demand journeys (a stretch goal; core in the ODPT version)
- Chain several errands in one day
- Make or confirm bookings, or claim that a booking is available
- Measure actual demand or the number of residents affected
- Find the best timetable automatically
- Store real personal data

## 3. The shape of a result

If we agree on this early, the engine and the screens can be built at the same time. The screens can start from
sample results. Here is a fictional example:

```json
{
  "outing_id": "demo-001",
  "status": "no_suitable_journey",
  "reason_code": "return_after_last_departure",
  "reason": "The stop is reached at 11:35, but the last suitable return bus leaves at 11:20.",
  "outward": { "arrive": "09:30" },
  "activity": { "start": "10:00", "end": "11:30" },
  "return": null,
  "assumptions": { "max_walk_min": 10, "max_transfers": 1 },
  "data_version": "sample"
}
```

`status` is one of `works_by_timetable`, `no_suitable_journey` or `unable_to_determine`. The ODPT version adds
`potentially_works_with_on_demand`.

## 4. Data

| Data | Source | Licence | Notes |
|---|---|---|---|
| Annaka City route bus (An-bus) GTFS | GTFS Data Repository, `annakacity/annakashi-rosenbus` | CC BY 4.0 | 4 routes (KS, LL, RL, MS). Valid 2026-05-15 to 2027-03-31. No service on Sundays, public holidays or Dec 30–Jan 3. The Annaka Station–City Hall line and the Usui line are not included. |

Download URL: `https://api.gtfs-data.jp/v2/organizations/annakacity/feeds/annakashi-rosenbus/files/feed.zip`

JR East data on ODPT is under the Challenge-only licence and may not cover the Shinetsu Line. We don't use it in the
class version.

## 5. Units

| Unit | Requirements | Done when | Who |
|---|---|---|---|
| Repository, README, project instructions for the AI tools | — | Everyone can run it locally | Alex |
| Fixed-route data import | R1 | Timetables load, and missing values stay missing rather than becoming 0 | Taka |
| Journey engine | R2, R3, R4 | Results match the five outings checked by hand | Taka |
| Result card | R4, R7 | It displays the sample results above | Alex |
| Test outing set | R5 | It covers works, fails and unable to determine, with some cases kept unseen | Both |
| Scenario comparison | R6 | It shows which test outings improve, worsen, stay the same or stay unresolved | Both |
| Plain-language explanation | R8 | It explains a result, and the result still appears if the AI fails | To decide |

Each unit follows the same steps: write down the expected input and output, write the test, approve the AI's plan,
check the result, have one other person review it, and show it at the next meeting.

## 6. Questions to decide together

1. **Login:** the term project doesn't require it. Do we still need it for the class version, or could we skip it
   and keep the class and ODPT versions closer?
2. **Screens:** two workspaces, or one simpler screen for now? Either way, we should keep the comparison of
   journeys helped and harmed.
3. **Test cases:** start with five and grow toward 20–30?
4. **AI explanation (R8):** build it after the core works, or leave it as a stretch goal?

---

# 開発の方針（Build Brief）

何を作るか。2人が合意したときだけ変えます。いつ・誰がは [plan.md](plan.md) にあります。
英語が先、日本語が後です。食い違いがあれば両方を直します。

## 1. 授業版でできること

| # | 要件 |
|---|---|
| R1 | 対象の路線データを、出典・取得日・有効な運行日と一緒に読み込む。 |
| R2 | 外出1回の条件を受け取る（出発地、目的地、日付、用事の時間、帰りの期限、徒歩と乗り換えの上限）。 |
| R3 | 行き、目的地での時間、帰りまでを、コードで通して判定する。 |
| R4 | 結果を理由と一緒に1つ返す（時刻表の上で行ける／行ける便がない／判定できない）。 |
| R5 | 記録された一連のテスト用の外出を、同じエンジンで判定する。 |
| R6 | 仮の時刻表変更を当てて、改善・悪化・変わらない・未解決の外出を示す。 |
| R7 | どの結果にも、前提とデータの日付を表示する。 |
| R8 | 結果を平易な言葉で説明する。結果そのものはコードが出し、AI が止まっても表示される。 |

R2 について、授業版で使う目的地は1件でも、エンジンの入力は目的地のリストにする。こうしておくと、ODPT 版で
エンジンを作り直さずに目的地を増やせる。

## 2. やらないこと

- オンデマンドの経路計算（余裕があれば。ODPT 版では中核）
- 1日に複数の用事をつなぐこと
- 予約の実行や確定、予約が取れるという断言
- 実際の需要や影響を受ける住民数の測定
- 最適な時刻表の自動探索
- 実在の個人データの保存

## 3. 判定結果の形

これを早めに決めると、エンジンと画面を同時に作れます。画面は見本の結果から作り始められます。
見本は上の英語版の JSON を使います（架空の例です）。

`status` は `works_by_timetable`、`no_suitable_journey`、`unable_to_determine` のいずれかです。
ODPT 版で `potentially_works_with_on_demand` を足します。

## 4. データ

| データ | 出どころ | ライセンス | メモ |
|---|---|---|---|
| 安中市路線バス（あんバス）の GTFS | GTFS データリポジトリ `annakacity/annakashi-rosenbus` | CC BY 4.0 | 4路線（KS、LL、RL、MS）。有効期間 2026/5/15〜2027/3/31。日曜・祝日・12/30〜1/3 は運休。安中駅−市役所線と碓氷線は入っていない |

取得の URL は英語版を見てください。

ODPT の JR 東日本のデータはチャレンジ限定のライセンスで、信越本線が入っているかも分かりません。授業版では使いません。

## 5. 作る単位

| 単位 | 要件 | 完了の条件 | 担当 |
|---|---|---|---|
| レポジトリ、README、AI ツール向けの指示 | — | 全員が手元で動かせる | Alex |
| 路線データの読み込み | R1 | 時刻表を読み込め、欠けた値を 0 にせず欠けたまま扱う | Taka |
| 判定エンジン | R2、R3、R4 | 手で確認した5件と結果が一致する | Taka |
| 結果カード | R4、R7 | 上の見本の結果を表示できる | Alex |
| テスト用の外出セット | R5 | 行ける・行けない・判定できないを含み、一部を未見のまま残す | 2人 |
| シナリオ比較 | R6 | テスト用の外出が、改善・悪化・変わらない・未解決のどれかを示せる | 2人 |
| 平易な説明 | R8 | 結果を説明でき、AI が止まっても結果は表示される | 未定 |

どの単位も同じ手順で進めます。入力と出力を書く、テストを書く、AI の計画を承認する、結果を確かめる、
もう1人が確認する、次の定例で見せる、の順です。

## 6. 一緒に決めること

1. **ログイン：** 授業プロジェクトの必須要件ではありません。授業版にそれでも要るか、なくして ODPT 版に近づけるか。
2. **画面：** 2つの作業画面にするか、当面は1つの簡単な画面にするか。どちらでも、助かる移動と困る移動の比較は残したい。
3. **テストケース：** 5件から始めて、20〜30件へ増やすか。
4. **AI の説明（R8）：** 中核が動いてから作るか、余裕があれば扱いにするか。
