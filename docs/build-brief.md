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
| R9 | Show the planner grouped checks from **fictional** resident submissions: coarse groups only (area, time band, activity type), small groups withheld or merged, counts labelled as checks, not residents or demand, and kept separate from the test-outing results. No real resident data. |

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
| Resident checks for the planner (fictional) | R9 | The planner sees grouped checks from fictional submissions, labelled as checks, separate from test outings; a resident's own outing is never shown | To decide |

Each unit follows the same steps: write down the expected input and output, write the test, approve the AI's plan,
check the result, have one other person review it, and show it at the next meeting.

## 6. Questions to decide together

1. **Login:** the term project doesn't require it. Do we still need it for the class version, or could we skip it
   and keep the class and ODPT versions closer?
2. **Screens:** two workspaces, or one simpler screen for now? Either way, we should keep the comparison of
   journeys helped and harmed.
3. **Test cases:** start with five and grow toward 20–30?
4. **AI explanation (R8):** build it after the core works, or leave it as a stretch goal?

## Decision log

Newest first. Old entries are not rewritten.

### 2026-11-18 17:36 — R9: the planner sees grouped checks from fictional resident submissions (decided, for Dec 3)

- **Question:** for the class final, should the planner also see what residents enter, without real data?
- **Considered:** the proposal keeps it optional for the class version (Solution Flow 13–15) and says the planner
  must not depend on it. Earlier today it was listed only as an option after the midpoint (plan decision log, 17:14).
- **Decided (Alex, in the Nov 18 meeting):** yes, for Dec 3. Fictional submissions only. Group coarsely before
  keeping anything; withhold or merge small groups; label counts as checks, not residents or demand; keep it apart
  from the test-outing results; a resident's own outing is never shown to the planner. "Store real personal data"
  and "measure actual demand" stay in "What it will not do".
- **Open:** who builds it and when; it adds to the hours question (plan decision log, 16:50).
- **Body changes:** section 1, new R9; section 5, new unit.

### 2026-11-18 16:36 — The 1.125 proposal documents compared with the current build (open)

- **Question:** Alex is preparing the 1.125 submission from five documents in the course's Drive folder
  (proposal.pdf, proposal.pptx, Life_Without_Driving_Flows.pptx, P2 - Solution Flow.docx, P2 - Solution Flow
  Q&A.docx, all dated Oct 29). Do they contradict what we are building now?
- **Found — where they agree:** an outing is origin → one destination → time there → return; code calculates and AI
  explains; the four result kinds; missing data is never "no service"; source, retrieval date and service dates are
  kept; Python and SQLite; test outings are ours, with hand-checked answers and a held-out subset. The `outings/`
  files drafted on Nov 18 match "each case has a date, origin, destination, visit duration, return/walking limits,
  manually checked result + sources".
- **Found — where they differ:**

  | # | The documents (Alex's proposal) | This brief, plan.md and the code | Weight |
  |---|---|---|---|
  | 1 | Midpoint (~Nov 19): working engine + both workspaces (resident and planner), role checks, baseline map. The Solution Flow: "demonstrate the complete form → calculation → planner workflow" at the midpoint | Midpoint shows command output only. No screens, roles or map | High. The video must explain what changed from the proposal. A wireframe could help |
  | 2 | Accounts and role checks are class core. A pass condition: UI, API and AI-tool tests block other users' private data | Question 1 below ("Login") is open | High. The proposal already commits to it |
  | 3 | AI explanation and a 20-prompt evaluation are class core ("1.125 core – … AI evaluation") | R8 is "to decide" or a stretch goal | High |
  | 4 | At most one transfer each way, and walking connections (class scope) | Direct buses only, no walking | Medium. Following the proposal, transfers and walking are needed before the class final |
  | 5 | Fares and a budget limit in the input and the result | R2 has no cost. The engine does not handle fares | Medium |
  | 6 | Number of hand-checked cases: proposal.pdf says 20–30, proposal.pptx says 10–15 | Question 3 below: start with five, grow toward 20–30 | Medium. The two proposal files disagree; the pptx was edited later (Oct 29 14:11; the pdf 10:44) |
  | 7 | FastAPI, pandas, RAG + LLM, a map (Leaflet or Google Maps) | Python standard library and SQLite only; stack "to be confirmed" | Low. The video names only what we actually use |
  | 8 | Planner map, batch runs, 3–5 destinations | No map in this brief; one origin–destination pair so far | Low to medium. Scope for the final |
  | 9 | If a case starts at a bus stop, say so; home-to-home needs a checked walking link | Our outings start and end at a bus stop | Low. Say "from the stop" in the result or the outing file |

- **Considered:** today's command, tests and outing files can go ahead; nothing conflicts. Small addition: the
  city's KS timetable PDF as the source in the outing files.
- **Decided:** nothing yet. To settle with Alex: how the midpoint video explains the gap (1); login (2) and AI
  evaluation (3), which change this brief's requirements and section 6.
- **Body changes:** none yet.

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
| R9 | **架空の**住民の申し込みをまとめて、担当者に見せる。粗いまとまり（地域、時間帯、用事の種類）だけにし、少人数のまとまりは出さないか合わせる。数は「判定の回数」と書き、住民の数や需要とは書かない。テスト用の外出の結果とは分ける。実在の住民のデータは使わない。 |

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
| 担当者向けの住民の判定（架空） | R9 | 担当者が、架空の申し込みのまとめを、判定の回数として、テスト用の外出と分けて見られる。住民一人ひとりの外出は見えない | 未定 |

どの単位も同じ手順で進めます。入力と出力を書く、テストを書く、AI の計画を承認する、結果を確かめる、
もう1人が確認する、次の定例で見せる、の順です。

## 6. 一緒に決めること

1. **ログイン：** 授業プロジェクトの必須要件ではありません。授業版にそれでも要るか、なくして ODPT 版に近づけるか。
2. **画面：** 2つの作業画面にするか、当面は1つの簡単な画面にするか。どちらでも、助かる移動と困る移動の比較は残したい。
3. **テストケース：** 5件から始めて、20〜30件へ増やすか。
4. **AI の説明（R8）：** 中核が動いてから作るか、余裕があれば扱いにするか。

## 経緯

新しい順。過去の項目は書き換えない。

### 2026-11-18 17:36 — R9：担当者が、架空の住民の申し込みのまとめを見る（決定、12/3 向け）

- **問い：** 授業の最終で、担当者は、実在のデータを使わずに、住民が入れたものも見られるようにするか
- **考えたこと：** 提案では授業版の任意の機能（Solution Flow の13〜15）で、担当者はそれに頼ってはいけないとしている。今日の早い時間には、
  中間の後の選択肢として書いただけだった（plan.md の経緯、17:14）
- **決めたこと（Alex、11/18 の定例）：** 12/3 に向けて入れる。架空の申し込みだけ。残す前に粗くまとめる。少人数のまとまりは出さないか合わせる。
  数は判定の回数と書き、住民の数や需要とは書かない。テスト用の外出の結果とは分ける。住民一人ひとりの外出は担当者に見せない。
  「実在の個人データの保存」と「実際の需要の測定」は「やらないこと」に残す
- **未決：** 誰がいつ作るか。時間の問い（plan.md の経緯、16:50）に加わる
- **本文の変更：** 1に R9 を追加。5に単位を追加

### 2026-11-18 16:36 — 1.125 の提案の文書と、今作っているものの比較（未決）

- **問い：** Alex は、授業の Drive フォルダにある5つの文書（proposal.pdf、proposal.pptx、Life_Without_Driving_Flows.pptx、
  P2 - Solution Flow.docx、P2 - Solution Flow Q&A.docx。どれも 10/29）をもとに 1.125 の提出物を作っている。今作っているものと
  食い違わないか
- **分かったこと（一致）：** 外出の定義（出発地 → 目的地1つ → そこでの時間 → 帰り）。計算はコード、説明は AI。結果は4種類。
  欠けたデータを「便なし」にしない。出どころ・取得日・有効期間を残す。Python と SQLite。テスト用の外出は自分たちで決め、
  手で確かめた答えを持ち、一部を見ないで残す。11/18 に下書きした `outings/` のファイルは、文書の「各ケースに日付・出発地・
  目的地・滞在時間・期限・手で確かめた結果と出典」と合う
- **分かったこと（差）：**

  | # | 文書（Alex の提案） | この方針・plan.md・コード | 重さ |
  |---|---|---|---|
  | 1 | 中間（~11/19）：動くエンジンと、住民・担当者の2つの画面、役割のチェック、基準の地図。Solution Flow は「中間で、フォーム → 計算 → 担当者の流れを通しで見せる」 | 中間はコマンドの出力だけ。画面・役割・地図はない | 大。動画で提案からの変更を説明する必要がある。ワイヤーフレームが助けになる |
  | 2 | アカウントと役割のチェックは授業版の中核。合格の条件に「UI・API・AI ツールから他人のデータに触れない」 | 下の6の1（ログイン）が未決 | 大。提案ではもう約束している |
  | 3 | AI の説明と20問での評価は授業版の中核 | R8 は未定、または余裕があれば | 大 |
  | 4 | 乗り換えは片道1回まで、徒歩も含める（授業版の範囲） | 直通の便だけ、徒歩なし | 中。提案に従えば、授業の最終までに乗り換えと徒歩が要る |
  | 5 | 運賃と予算の上限を入力と結果に含む | R2 に費用はない。エンジンは運賃を扱わない | 中 |
  | 6 | 手で確かめるケースの数：proposal.pdf は 20–30件、proposal.pptx は 10–15件 | 下の6の3：5件から 20–30件へ | 中。提案の2つのファイルの間でも違う。pptx のほうが後で直されている（10/29 14:11、pdf は 10:44） |
  | 7 | FastAPI、pandas、RAG + LLM、地図（Leaflet か Google Maps） | Python の標準機能と SQLite だけ。stack は要確認 | 小。動画では実際に使っているものだけを言う |
  | 8 | 担当者の地図、まとめての判定、3–5か所の目的地 | 地図はこの方針にない。外出は1区間だけ | 小〜中。最終に向けた範囲の話 |
  | 9 | 出発地がバス停ならそう言う。家から家までには徒歩の確認が要る | 今の外出はバス停から出てバス停に戻る | 小。結果か外出のファイルに「バス停から」と書く |

- **考えたこと：** 今日のコマンド・テスト・外出のファイルはこのまま進めてよい。食い違いはない。小さな足しとして、外出のファイルに
  市の KS 線の時刻表 PDF を出典として入れる
- **決めたこと：** まだなし。Alex と決めること：中間の動画で差をどう説明するか（1）、ログイン（2）と AI の評価（3）。2と3は、
  この方針の要件と6の「一緒に決めること」を変える
- **本文の変更：** まだなし
