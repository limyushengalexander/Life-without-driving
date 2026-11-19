# Midpoint video (Nov 19): outline

**Draft, 2026-11-17.** An outline for the about 4-minute video, to finish together on Nov 18. Alex records and
submits it. The parts and times come from the professor (see [plan.md](plan.md), "Ready for the midpoint").
English first, Japanese below. Everything here comes from this repository. Anything marked **[to fill]** is not
decided yet.

| Part | Time | What we say | What is on screen |
|---|---|---|---|
| Introduction | 10 s | The project name, Life Without Driving. **[to fill: who is introduced and by what name; to decide with Alex]** | Title slide |
| Pitch | 30 s | Someone without a car wants to make an outing and get back the same day. Can they do it by bus? The app checks the whole outing in code: the journey there, the time at the destination, the journey back. It says "works by the published timetable", not "works". First study area: Annaka, Japan. **[to fill: why it matters, in our own words; no numbers we have not checked]** | Map or photo of Annaka; the three parts of an outing |
| Technology | 30 s | Python and SQLite. The An-bus timetable as GTFS open data (Annaka City, CC BY 4.0, 4 routes). uv and pytest. Claude Code as the AI coding tool, with every prompt logged. Rule: code calculates, AI explains. | Diagram: GTFS → data layer (SQLite) → engine → result |
| Code | 1 min | (1) The data layer is the only part that reads the database (`src/lwd/data/timetable.py`). (2) The engine checks outward, activity and return, and gives one result with a reason (`src/lwd/engine/journey.py`, `check_outing`). (3) Missing data stays unknown, never 0. (4) Tests come first, including two outings checked by hand against the city's timetable. | Short views of the two files and the test list |
| Demo | 1 min | Run two outings on the real data. Outing 1 (Tue Nov 17): leave Minorigaoka 3-bangai 09:18, reach Beisia Mall entrance 09:47, 60 minutes, back on the 12:07, home 12:28: works by the timetable. Outing 2 (Sat Nov 14): reach the mall 16:27, but no later bus back on Saturdays: no suitable journey, with the reason. | Terminal: the command from the R3 draft (to approve on Nov 18), then `uv run pytest` |
| Risks | 30 s | Direct buses only. Walking minutes are given by the person, not calculated. Two lines (Annaka Station–City Hall, Usui) are not in the open data. Results depend on the timetable date; a timetable change means checking again. When an outing fails, only the first reason is shown; a second problem can be hidden (kept, decided Nov 18). **[to fill: which of the others to keep]** | List on a slide |
| Next steps | 30 s | Five hand-checked outings and a test outing set (Nov 20); a result card that shows the assumptions and data date; comparing a timetable change: which outings improve or get worse (Nov 27); README so others can install and run it (Dec 3). | Timeline from plan.md |

**Still to decide on Nov 18:** the wording for the Pitch and Introduction; which risks to keep; slides, screen
recording or both; whether the Demo shows Japanese or English output.

---

# 中間の動画（11/19）：骨組み

**下書き、2026-11-17。** 約4分の動画の骨組み。11/18 に2人で仕上げる。録画と提出は Alex。部分と時間は先生の指定
（[plan.md](plan.md) の「中間（11/19）に向けて」）。英語が先、日本語が後。中身はすべてこのリポジトリにあるもの。
**［未定］** はまだ決めていないところ。

| 部分 | 時間 | 話すこと | 画面 |
|---|---|---|---|
| Introduction | 10秒 | プロジェクト名 Life Without Driving。**［未定：誰をどの名前で紹介するか。Alex と決める］** | タイトルのスライド |
| Pitch | 30秒 | 車のない人が外出して、その日のうちに帰りたい。バスでできるか。アプリは、行き・目的地での時間・帰りまでをコードで通して判定する。「行ける」ではなく「時刻表の上で行ける」と言う。最初の地域は安中市。**［未定：なぜ大事か、自分たちの言葉で。確かめていない数字は使わない］** | 安中市の地図か写真、外出の3つの部分 |
| Technology | 30秒 | Python と SQLite。あんバスの時刻表（GTFS のオープンデータ、安中市、CC BY 4.0、4路線）。uv と pytest。AI のコーディングツールは Claude Code で、プロンプトはすべて記録。決まり：計算はコード、説明は AI | 図：GTFS → データの層（SQLite）→ エンジン → 結果 |
| Code | 1分 | (1) データベースを読むのはデータの層だけ（`src/lwd/data/timetable.py`）。(2) エンジンが行き・用事・帰りを判定し、理由つきの結果を1つ返す（`src/lwd/engine/journey.py` の `check_outing`）。(3) 欠けたデータは 0 にせず「不明」のまま。(4) テストを先に書く。市の時刻表と手で照らした2件の外出も入っている | 2つのファイルとテストの一覧を短く映す |
| Demo | 1分 | 本物のデータで2件を判定。1件目（11/17 火）：みのりが丘３番街 9:18 発、ベイシアモール入口 9:47 着、用事60分、帰り 12:07 発、12:28 着で、時刻表の上で行ける。2件目（11/14 土）：16:27 にモールに着くが、土曜はそのあと帰りの便がない。適した便なし、と理由つきで出る | ターミナル：R3 の下書きのコマンド（11/18 に承認）、そのあと `uv run pytest` |
| Risks | 30秒 | 直通の便だけ。徒歩の分数は本人が与えるもので、計算はしない。2つの路線（安中駅−市役所線、碓氷線）がオープンデータにない。結果は時刻表の日付に左右され、時刻表が変われば確かめ直す。外出が成り立たないときは最初の理由だけを出す。2つ目の問題は隠れることがある（残す。11/18 に決定）。**［未定：ほかのどれを残すか］** | スライドに一覧 |
| Next steps | 30秒 | 手で確かめた5件とテスト用の外出セット（11/20）。前提とデータの日付を見せる結果カード。時刻表を変えたとき、どの外出が良くなり、どれが悪くなるかの比較（11/27）。ほかの人が入れて動かせる README（12/3） | plan.md の日程 |

**11/18 に決めること：** Pitch と Introduction の言い回し。どのリスクを残すか。スライドか画面録画か両方か。Demo の出力を
日本語にするか英語にするか。
