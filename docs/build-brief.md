# Build Brief

What we are building. It changes only when we both agree. When and who is in [plan.md](plan.md).
English first, Japanese below. If the two differ, fix both.

## 1. What the class version must do

| # | Requirement |
|---|---|
| R1 | Import the selected fixed-route services, keeping source, retrieval date and valid service dates. |
| R2 | Accept and confirm one outing: start, destination, date, activity window or fixed appointment and duration, return deadline, walking and transfer limits, and budget. |
| R3 | Check the whole outing in code: outward journey, time at the destination, return journey; include checked walking connections, at most one transfer each way, and known fares without treating unknown fares as zero. |
| R4 | Return one result with its reason: works by the published timetable, no suitable journey, or unable to determine. |
| R5 | Run a documented set of test outings through the same engine; keep a held-out subset and store a versioned planner baseline. Working target: 20–30 hand-checked outings (source difference below). |
| R6 | Apply 2–3 predefined hypothetical timetable changes to copies of the baseline and show which outings improve, worsen, stay the same or stay unresolved. |
| R7 | Show the assumptions, source/retrieval date and service-validity dates with results, with data-version references retained. |
| R8 | Provide grounded AI explanations and limited follow-up questions, with citations or explicit uncertainty. The code result and basic explanation still appear if the AI fails. Evaluate with 20 prompts. |
| R9 | Show the planner grouped checks from **fictional** resident submissions: coarse groups only (area, time band, activity type), small groups withheld or merged, counts labelled as checks, not residents or demand, and kept separate from the test-outing results. No real resident data. |

For R2, the engine's input should be a list of destinations, even though the class version uses only one. This
lets the ODPT version add more destinations without rebuilding the engine.

### Full proposal target for Dec 3 (confirmed Nov 19)

The requirements above describe the **target**, not what is all implemented today. Alex confirmed the full
class-final scope of `proposal.pdf`, `proposal.pptx`, `Life_Without_Driving_Flows.pptx`,
`P2 - Solution Flow.docx`, and `P2 - Solution Flow Q&A.docx`, plus R9. The detailed delivery checklist is in
[plan.md](plan.md#current-class-final-target-confirmed-nov-19).

The class final also includes both resident and planner workspaces, fictional role accounts with server-enforced
permissions, private saved fictional outings, and a planner map, filters, sortable results and evidence/report
export. Cover selected origins and 3–5 destinations, with a batch-computed stored baseline and a labelled test
data refresh. These are cross-cutting commitments, not additional requirement numbers.

Final evidence includes a held-out subset of hand-checked outings; repeatable scenario gains and losses;
20 AI prompts with zero invented travel-critical facts in that test set; UI, API and AI-tool permission tests;
three proxy testers; and another student reproducing the demo from the documented data snapshot.

The source documents disagree on case count: the proposal slides say 10–15; the PDF, flow deck and Word documents
say 20–30. The working target is 20–30 to cover the fuller scope. Five cases are an intermediate milestone.
Given walking minutes remain the current implementation; checked connections and walking/transfer limits are
final work. Automatic walking from arbitrary locations remains ODPT work. Features explicitly optional in the
originals remain optional unless separately adopted, as R9 was.

Timetable and appointment times use Japan local time. Results must identify the selected-service coverage;
a fixed-route failure excludes unassessed Anna-car options, rather than ruling out every car-free outing.

### Current midpoint slice (Nov 19)

The resident form now has validation, confirmation, a source-labelled result and private saves. Fictional
resident/planner roles are enforced on the server. The planner reads a stored five-case baseline with counts,
status filtering and a geographic map. See the [workspace unit](units/midpoint-workspaces.md) for the frozen
contract, access model and verification. Two cases have human checks; three new source checks await human
confirmation. This is the direct-bus, one-destination, supplied-walking midpoint slice, not completion of all
R1–R9. The Dec 3 target above remains unchanged. On November 19 Alex authorized pushing these changes
to this GitHub repository's `main` branch; the application continues to run locally.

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
| Journey engine | R2, R3, R4 | Results match the documented hand-checked outings, including the held-out subset; five is an intermediate milestone | Taka |
| Result card | R4, R7 | It displays the sample results above | Alex |
| Test outing set | R5 | It covers works, fails and unable to determine, with some cases kept unseen | Both |
| Scenario comparison | R6 | It shows which test outings improve, worsen, stay the same or stay unresolved | Both |
| Grounded AI explanation and evaluation | R8 | Cited/uncertain explanations pass the 20-prompt evaluation; the code result and basic explanation still appear if AI fails | To assign |
| Resident checks for the planner (fictional) | R9 | The planner sees grouped checks from fictional submissions, labelled as checks, separate from test outings; a resident's own outing is never shown | To decide |
| Accounts, private saved outings and permission tests | Across R2–R9 | Server-side checks protect each account's data and planner actions through UI, API and AI tools | To assign |
| Planner map, stored baseline, evidence export and data-refresh demonstration | R1, R4–R7 | The planner can inspect and reproduce baseline/scenario results and a labelled update | To assign |

Each unit follows the same steps: write down the expected input and output, write the test, approve the AI's plan,
check the result, have one other person review it, and show it at the next meeting.

## 6. Questions to decide together

1. **Owners and hours:** allocate the added work needed for the full Dec 3 target, especially accounts, AI and R9.
2. **Detailed design:** agree the account/permission model, final result format, planner map and evidence export.
3. **Test cases:** select the 20–30 working set, its held-out subset and the 2–3 scenarios; preserve independent checks.
4. **AI explanation (R8):** choose the implementation, approved source material and evaluation rubric. R8 is required
   for the class final; it is no longer a stretch-goal decision.

## Decision log

Newest first. Old entries are not rewritten.

### 2026-11-19 13:33 — Login stays in the class version (decided together)

- **Question:** the Nov 13 question "does the class version need login?" was replaced in Alex's Nov 19 commit by
  "accounts are final work" without Taka's agreement. Do we both agree?
- **Considered:** keep it (already built and tested; roles checked on the server, passwords hashed, so the Nov 18
  worry about a login that only looks real no longer applies; the proposal promised it), or drop it for Dec 3 to
  stay closer to the ODPT version.
- **Decided:** keep login and roles in the class version (Taka agreed at 13:33; Alex had decided it on Nov 19). The
  ODPT version stays public without login, as in plan.md. The detailed account design is still question 2 above.
- **Body changes:** none.

### 2026-11-19 03:57:50.209 — Midpoint workspaces authorized and implemented locally

Alex requested the original proposal's midpoint workflow before recording. The current body now distinguishes
its direct-bus slice from the full Dec 3 target; detailed decisions and evidence are in the
[workspace unit](units/midpoint-workspaces.md). Earlier scope decisions are retained.

### 2026-11-19 — Full proposal class scope confirmed for Dec 3 (decided by Alex)

- **Question:** should the earlier open scope questions still allow omitting proposal commitments?
- **Considered:** all five source documents, their class/ODPT distinctions, the case-count disagreement, and R9.
- **Decided:** work towards the full class-final proposal scope by Dec 3, as Alex directed. Keep all R1–R9
  identifiers and add the cross-cutting acceptance checks explicitly. Use 20–30 cases as the working target to
  cover the stricter sources. This does not claim completion or assume additional hours from either collaborator.
- **Body changes:** expanded R2, R3 and R5–R8; added the full-target section and missing units; replaced the old
  scope-reduction questions with implementation and allocation questions. The earlier decisions remain unchanged.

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
| R2 | 外出1回の条件を受け取り確認する（出発地、目的地、日付、到着時間帯または固定の予約時刻と滞在時間、帰宅期限、徒歩・乗り換えの上限、予算）。 |
| R3 | 行き、用事、帰りをコードで通して判定する。確認済みの徒歩接続、片道1回までの乗り換え、分かる運賃を含み、不明な運賃を0にしない。 |
| R4 | 結果を理由と一緒に1つ返す（時刻表の上で行ける／行ける便がない／判定できない）。 |
| R5 | 記録された外出を同じエンジンで判定し、一部を未見で残し、担当者の基準を保存・版管理する。作業上の目標は手で確認した20〜30件（文書間の差は下記）。 |
| R6 | 基準のコピーに事前に決めた2〜3通りの仮の時刻表変更を当て、改善・悪化・変化なし・未解決の外出を示す。 |
| R7 | 結果に前提、出典・取得日、有効な運行日を示し、データの版への参照を残す。 |
| R8 | 根拠に基づく AI の説明と限定した追加質問に、引用または不明の明示を付ける。AI が失敗してもコードの結果と基本の説明を出す。20問で評価する。 |
| R9 | **架空の**住民の申し込みをまとめて、担当者に見せる。粗いまとまり（地域、時間帯、用事の種類）だけにし、少人数のまとまりは出さないか合わせる。数は「判定の回数」と書き、住民の数や需要とは書かない。テスト用の外出の結果とは分ける。実在の住民のデータは使わない。 |

R2 について、授業版で使う目的地は1件でも、エンジンの入力は目的地のリストにする。こうしておくと、ODPT 版で
エンジンを作り直さずに目的地を増やせる。

### 12/3 に向けた提案の全範囲（11/19 に確認）

上の要件は**目標**であり、すべてが今実装済みという意味ではありません。Alex は、`proposal.pdf`、`proposal.pptx`、
`Life_Without_Driving_Flows.pptx`、`P2 - Solution Flow.docx`、`P2 - Solution Flow Q&A.docx` の授業最終の全範囲と
R9 を目標として確認しました。詳しい項目は [plan.md](plan.md#current-class-final-target-confirmed-nov-19) にあります。

授業の最終には、住民・担当者の両画面、サーバーで権限を守る架空の役割別アカウント、自分だけが見られる架空の保存済み外出、
担当者の地図・絞り込み・並べ替え可能な結果・根拠やレポートの出力も含めます。選定した出発地と3〜5か所の目的地を対象にし、
バッチ計算して保存した基準と、テストと明記したデータ更新を示します。これらは横断的な約束で、新しい要件番号は付けません。

最終の証拠は、手で確認した外出の未見の一部、再現可能なシナリオの改善と悪化、移動に重要な事実の捏造が0件の AI 評価20問、
UI・API・AI ツールの権限テスト、代理利用者3人のテスト、別の学生による記録済みのデータの写しからの再現です。

ケース数は文書間で違い、提案のスライドは10〜15件、PDF・フローのスライド・Word 文書は20〜30件です。広い方の範囲を満たす
ため、作業上の目標を20〜30件とします。5件は途中の目標です。現在は入力された徒歩時間を使い、接続の確認と徒歩・乗り換えの
上限は最終に向けて仕上げます。任意の地点からの自動徒歩計算は ODPT 向けです。元の文書で任意の機能は、R9 のように別途
採用したもの以外は任意のままです。

時刻表と予約には日本の現地時刻を使います。結果には対象のサービスを示します。固定路線で成り立たなくても未評価のあんなカーは
含まれず、車なしの外出すべてが不可能という意味ではありません。

### 現在の中間の範囲（11/19）

住民フォームは検証・確認・出典付きの結果・本人だけの保存を備え、住民／担当者の役割をサーバーで確認します。
担当者は保存した5件の基準の件数・結果の絞り込み・地理座標の地図を見ます。固定した契約・権限・検証は
[画面の単位](units/midpoint-workspaces.md)を参照。人が照合済み2件、出典照合後の人の確認待ち3件です。
直通・目的地1件・入力された徒歩の中間の範囲であり、R1〜R9すべての完了ではありません。
上の12/3 の目標を維持します。11月19日にAlexがこのGitHubリポジトリの`main`へのpushを指示しました。
アプリは引き続きローカルで実行します。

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
| 判定エンジン | R2、R3、R4 | 未見の一部を含む、記録して手で確認した外出と結果が一致する。5件は途中の目標 | Taka |
| 結果カード | R4、R7 | 上の見本の結果を表示できる | Alex |
| テスト用の外出セット | R5 | 行ける・行けない・判定できないを含み、一部を未見のまま残す | 2人 |
| シナリオ比較 | R6 | テスト用の外出が、改善・悪化・変わらない・未解決のどれかを示せる | 2人 |
| 根拠に基づく AI の説明と評価 | R8 | 引用・不明の明示を含む説明が20問の評価を通り、AI が失敗してもコードの結果と基本の説明が出る | 担当を決める |
| 担当者向けの住民の判定（架空） | R9 | 担当者が、架空の申し込みのまとめを、判定の回数として、テスト用の外出と分けて見られる。住民一人ひとりの外出は見えない | 未定 |
| アカウント、非公開の保存済み外出、権限テスト | R2〜R9 を横断 | サーバー側の確認で、UI・API・AI ツールを通じた各アカウントのデータと担当者の操作を守る | 担当を決める |
| 担当者の地図、保存した基準、根拠の出力、データ更新の実演 | R1、R4〜R7 | 基準・シナリオの結果と、明示したテスト更新を確認・再現できる | 担当を決める |

どの単位も同じ手順で進めます。入力と出力を書く、テストを書く、AI の計画を承認する、結果を確かめる、
もう1人が確認する、次の定例で見せる、の順です。

## 6. 一緒に決めること

1. **担当と時間：** 12/3 の全範囲に必要な追加作業を割り当てる。特にアカウント、AI、R9。
2. **詳しい設計：** アカウントと権限、最終の結果の形、担当者の地図、根拠の出力を決める。
3. **テストケース：** 作業上の20〜30件と未見の一部、2〜3通りのシナリオを選び、独立した確認を保つ。
4. **AI の説明（R8）：** 実装、使える出典、評価基準を決める。R8 は授業の最終で必須であり、任意にするかの問いではない。

## 経緯

新しい順。過去の項目は書き換えない。

### 2026-11-19 13:33 — 授業版はログインを残す（ふたりで決定）

- **問い：** 11/13 の「授業版にログインは要るか」は、11/19 の Alex のコミットで、Taka の合意なしに「アカウントは最終の作業」に
  置き換わっていた。ふたりとも同意か
- **考えたこと：** 残す（もう作ってテストもある。役割はサーバーで確かめ、パスワードはハッシュで保存するので、11/18 の
  「見た目だけのログイン」という心配は当たらない。プロポーサルで約束している）か、12/3 では外して ODPT 版に近づけるか
- **決めたこと：** 授業版にログインと役割を残す（Taka が 13:33 に同意。Alex は 11/19 に決めていた）。ODPT 版は plan.md の
  とおりログインなしの公開版。アカウントの詳しい設計は、上の問い2のまま
- **本文の変更：** なし

### 2026-11-19 03:57:50.209 — 中間の両画面を指示によりローカル実装

Alex が録画前に元の提案の中間の流れを作るよう指示しました。本文では直通の中間と12/3 の全体目標を区別し、
詳細な判断と証拠を[画面の単位](units/midpoint-workspaces.md)に記録しました。以前の範囲の経緯は維持します。

### 2026-11-19 — 提案の授業版の全範囲を12/3 に向けて確認（Alex が決定）

- **問い：** 以前の未決の範囲の問いは、まだ提案の約束を省く選択肢を残すのか。
- **考えたこと：** 5つの元文書、授業と ODPT の違い、ケース数の食い違い、R9。
- **決めたこと：** Alex の指示どおり、12/3 までに提案の授業最終の全範囲を実現する目標で進める。R1〜R9 の番号は維持し、
  横断的な確認項目を明記する。広い方の出典を満たすため、作業上のケース数は20〜30件とする。完成済みと主張するものではなく、
  どちらの共同作業者についても追加の空き時間を仮定しない。
- **本文の変更：** R2・R3・R5〜R8 を具体化。全範囲の節と不足していた単位を追加。範囲を縮めるかの問いを実装・配分の問いに
  置き換えた。以前の経緯は変更していない。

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
