# Unit: explanation and follow-up questions (R8a–R8c, planner P1 and P2)

Related: the [journey check](r3-journey-check.md) (the result being explained) and the build brief §2 (R8a–R8c,
D-45). Current status is in the README only.

## Goal

Explain one checked outing in plain language, citing the data used or saying what is uncertain (R8a); answer
follow-up questions using only that result and its data (R8c); and still show the result and its reason when the
explanation is unavailable (R8b). For the planner (P1, Tier 2): explain what one timetable change (an R6 scenario)
does to the reference outings, and answer questions about it. Code calculates; the AI only explains.

## Input and output

`explain(outing, result, ai, question=None, history=None, lang="ja", known_stops=())` in `src/lwd/explain/`.
Returns `source` (`ai` or `fixed`), `text`, `cited_fields`, `uncertain` and `ai_problem` (why the fixed sentence was
used, or empty). Command:

```
uv run --extra ai python scripts/explain_outing.py outings/tc-001.json [--question "..."] [--lang en]
```

Planner (P1): `explain_comparison(comparison, ai, question=None, history=None, lang="ja", known_stops=())`, where
`comparison` is the output of `lwd.engine.scenarios.compare` (the scenario, the counts per label and each outing's
results before and after). Same return shape. Command: `uv run --extra ai python scripts/compare_scenario.py
scenarios/s1-remove-ks-1135.json --explain [--question "..."] [--lang en]`.

## How it works

1. The AI receives only `{"outing", "result"}` as JSON (fictional outings and results computed from the public
   timetable; no personal data), with rules: use only facts in the data, say "works by the published timetable",
   say what is missing, reply in JSON (`answer`, `cited_fields`, `uncertain`).
2. Code checks the reply before showing it. Every clock time (`8:13`, `8時13分`, `9時半`), yen amount (`1,200円`,
   `¥500`), number of minutes and known stop name in the answer must be in the data or in the person's own
   questions, and every cited field must exist in the data. Otherwise the answer is discarded.
3. Fixed sentence (R8b): with no AI configured, an AI error, a refusal, a reply that is not the expected JSON, or a
   discarded answer, the result's own `reason` (always written by the engine) is shown, with the problem.
4. Connection (D-45): the MIT Parley API in the Anthropic Messages format (`https://parley.api.mit.edu`, Bearer
   key), through the official `anthropic` package, an optional extra (`uv sync --extra ai`). Model
   `claude-opus-5-5`, effort `low`. Settings `LWD_AI_API_KEY`, `LWD_AI_BASE_URL`, `LWD_AI_MODEL` in the environment
   or the git-ignored `.env`; the key is never printed. On Bedrock (where Parley runs Claude), a requested reply
   format is best-effort and server-side fallback after a refusal is not available, so step 2 and step 3 matter.
5. Planner (P1, D-46): the same steps with `{"comparison"}` as the data and planner rules (the outings are a small
   fictional set, not residents; never treat "unresolved" as "no effect"; no passenger numbers, costs or
   recommendations). The check adds: every count of outings (`2件`, `3 outings`) must be one of the counts or the
   number of outings, and every outing id (`hc-001`) must be in the comparison; cited fields must start with
   `comparison.`. The fixed text is a summary written by code: the counts and the outings for each label except
   "unchanged". Yen amounts written inside the data's text (for example a reason's "budget of ¥400") count as data,
   for residents too. Not checked: whether a sentence pairs an outing with the right label.

## Tests

`tests/test_explain.py` (25 tests, a fake AI, no network): without an AI, AI error, refusal and non-JSON fall back to
the fixed sentence; a fenced JSON reply is read; a grounded answer is shown with its citations and uncertainty;
answers with a time, yen amount, minutes or known stop not in the data are discarded; a cited field that does not
exist is discarded; facts from the outing itself and from the person's question are allowed; follow-up questions
carry the same data and earlier turns; the AI is sent only outing and result and the rules; Japanese or English;
configuration without key, endpoint or model gives no AI. Real calls (Nov 24, 3): tc-001 explained in Japanese
(shown); a follow-up "what if the hospital ends at 12:00" first discarded for repeating 12:00 from the question,
then, after allowing the person's own facts, answered that the data do not say; hc-002 explained in English (shown).

`tests/test_explain_comparison.py` (13 tests): fixed summary in English and Japanese; AI error; a grounded answer is
shown; only the comparison and the planner rules are sent; follow-up question; wrong counts (Japanese and English),
an outing id not in the comparison, a time not in it and a cited field outside it are discarded; a yen amount in a
reason's text is data; `compare` counts the labels. Real call (Nov 25): S1 in Japanese, first discarded for "¥400"
(tc-004's budget, only in a reason's text), then, after the fix, shown: worsened hc-001 and tc-001, unchanged 7,
unresolved hc-005, with the uncertain points (no home time after the change, no delay data, fictional outings).

## Planner questions on the baseline (P2, Tier 3; D-49)

`explain_baseline(snapshot, ai, question=..., groups=None, lang="ja")` answers the planner's question about the
stored baseline (the versioned reference outings and results, `lwd.data.baseline`), optionally with the R9 grouped
counts. The AI gets `{"baseline"}` (its id, feed, counts per status and each outing with its result) and, if given,
`{"groups"}`. Checks as for P1: outing ids must be in the baseline; counts must be among the counts in the data;
cited fields start with `baseline.` or `groups.`. Fixed text: a summary of the baseline by status, written by code.
Command: `uv run --extra ai python scripts/ask_planner.py --question "..." [--groups area] [--lang en]`. Tests:
`tests/test_explain_baseline.py` (6). Real call (Nov 25, with groups by area): named hc-002 and hc-004 as failing
with their reasons, hc-005 as unresolved (not "no buses"), and 松井田 as the area with most failing checks. The AI
also compared shares by area itself (13 of 18 against 22 of 31), arithmetic not in the data that the checks cannot
see. The stored demo baseline is still the midpoint one (hc-001 to hc-005); `prepare_demo.py` rewrites it.

## Evaluation ([P] = 10 for Tier 2, 20 for Tier 3; D-47)

`evals/r8-prompts.json` holds the prompts: an outing (resident), a scenario (planner) or a question on the stored
baseline, optionally with R9 groups (baseline); an optional question; the language; what a good answer must do
(`good_answer`, for the person grading); and `must_admit_unknown` where the data cannot answer. p01–p10 are the
Tier 2 set, p01–p20 the Tier 3 set. `uv run --extra ai python scripts/run_r8_eval.py` runs them and saves
`evals/results/r8-<time>.json` with, per prompt, what the AI said (`ai_reply`, kept even when discarded), what was
shown, why it was discarded, and an empty `grade`. A person grades each one `correct`, `invented`, `missing` or
`wrong`, with a note; `--summary FILE` prints the counts. Code never marks an answer correct; it only flags a
`must_admit_unknown` prompt whose answer lists nothing as uncertain. Logic in `src/lwd/explain/evaluate.py`;
`tests/test_r8_eval.py` (14 tests, fake AI).

**The AI never sees expected answers or notes.** `input_only` removes `expected`, `reference_check`, `about` and the
other metadata fields from an outing (and its destination) before anything is sent; the reference outing files
carry them, so without this the AI would be given the answer.

**Graded run: `evals/results/r8-20261125-1128.json`** (20 prompts, Opus 5.5 via Parley, prompts not yet reviewed
by Taka): 19 shown, 1 discarded (p16: the AI worked out "the remaining 5" itself, a number not in the data), 0
flagged. Graded Nov 25 (Claude Code drafted every grade, Taka confirmed them as drafted): 19 correct, 1 missing
(p16, the fixed text shown does not answer the question), 0 invented, 0 wrong. Taka's reading: the answers are
accurate but say "not known" too often to be worth an AI (71 uncertain items in 20 answers); no change for now; to be judged on the finished screens (decision log, 17:14). The earlier runs (11:07, 11:18, 11:23) are not to be graded: in them the resident prompts
were sent the outing files' expected answers and notes, and 11:18 also had the "2時間" bug. Points for the grader:
p18 compares shares by area itself (arithmetic not in the data); p02 and p12 give the backup buses from the result.

## Not in this unit

The 20-prompt evaluation (Tier 3), screens
(Alex), re-checking the outing with new conditions from a question (the engine would have to run again).

## Decision log

Newest first. Old entries are not rewritten.

### 2026-11-27 14:55 — D-47 approved; the 20 prompts kept as drafted (Taka)

- **Question:** does Taka approve D-47, and are the 20 prompts and their good answers acceptable?
- **Decided:** yes to both (Taka, 14:55, "1,2,3は承認で"). D-47 is accepted (Alex agreed Nov 26). The prompt file
  says "reviewed by Taka on 2026-11-27 and kept as drafted". Taka also approved D-50 (Alex's approval not recorded).
- **Body changes:** none.

### 2026-11-25 17:14 — No change to the explanation for now (Taka)

- **Question:** send more computed facts and shorten the uncertain list (the open point of 17:11)?
- **Decided:** no (Taka, 17:14, "結構です"). Taka's view, recorded as said: the AI answers "I don't know" so often
  that it seems pointless ("わからないばかり答えてきて意味がないなと思う"); how useful it is cannot be judged until the
  finished screens are seen.
- **Body changes:** the paragraph on the graded run.

### 2026-11-25 17:11 — Run 1128 graded; too many "not known" answers (Claude Code, asked by Taka)

- **Question:** can Claude Code grade the 20 answers (Taka, 16:52)? Then Taka: "AIの説明がわかりませんばかりでAIを使う意味がない"
  (17:11).
- **Considered:** Claude Code grades alone (the same model family grading its own answers is not an evaluation), or
  Claude Code drafts and Taka decides the doubtful ones.
- **Decided:** Claude Code drafted every grade with a reason; Taka confirmed them as drafted, including the four
  doubtful ones (p07, p09, p12 correct; p16 missing). Result: 19 correct, 1 missing, 0 invented, 0 wrong.
- **Left open:** Taka's point. The 20 answers list 71 uncertain items. Many are things the code knows but does not
  send (the arrival time when late, the last bus back, the buses just missed at a transfer, the clock times of a
  time band); many repeat the same note (no delay data). Whether to send more computed facts and keep the uncertain
  list to the question is for Taka to decide; it would change what D-45 sends, so it needs a register row.
- **Body changes:** the paragraph on the graded run.

### 2026-11-25 11:28 — 20 prompts; the AI was being sent expected answers; "2時間" read as 2:00

- **Question:** two faults found while running the 20 prompts, and the Tier 3 prompt set.
- **Found:** (1) the resident explanation sent the whole outing file, including `expected`, `reference_check` and
  `about`, so the AI saw the expected answer and the hand-check reasoning (p12 quoted "the reference note"). This
  applies to every real resident call so far (Nov 24 and the 11:07, 11:18 and 11:23 runs). (2) The check read
  "2時間" (two hours) as the clock time 2:00 and discarded a correct answer (p11, 11:18).
- **Decided (Claude Code; fixes to keep to the existing rules, not new choices):** `input_only` strips metadata
  before sending, for residents and the baseline; "N時間" is not a clock time. 10 more prompts (p11–p20: 4
  resident, 2 planner, 4 baseline) and the harness runs baseline prompts. The run to grade is 11:28.
- **Body changes:** the evaluation section (rewritten: prompt kinds, `input_only`, the run to grade). Tests for both
  faults were written and run red before the fixes. One earlier test changed: the prompt set may now include the
  baseline kind.

### 2026-11-25 11:12 — Planner questions on the baseline (P2, D-49)

- **Question:** what does the AI get when the planner asks about the baseline, and how is the answer checked?
- **Considered:** the live reference outings or the stored, versioned baseline the planner screen shows; with or
  without the R9 groups.
- **Decided (proposed by Claude Code, within the order Taka approved; details not yet approved):** the stored
  baseline, with the R9 groups on request; P1's checks shared (`_check_planner`), with the baseline's ids and
  counts; a code-written summary as the fallback.
- **Body changes:** new section on P2; "not in this unit" drops P2. Tests were run red first (import error).

### 2026-11-25 11:08 — Evaluation harness and the first 10 prompts (D-47)

- **Question:** how is R8 evaluated with [P] prompts, given that the code check already blocks the facts it can
  check?
- **Considered:** grading by code (only the checkable facts, already blocked by construction) or by a person;
  recording only what was shown, or also the AI's own reply.
- **Decided (proposed by Claude Code, not yet approved):** a person grades every answer; the harness records the AI's
  own reply too, so the discard rate is measured and nothing is hidden; 10 draft prompts (8 resident, 2 planner, 5
  needing an unknown admitted) for Taka to review; the explanation layer now also returns `ai_reply`.
- **Body changes:** new section "Evaluation"; "not in this unit" keeps only the 20-prompt set and P2. Tests were run
  red first (import error, then the missing prompt file).

### 2026-11-25 11:02 — Planner explanation of a comparison (P1, D-46)

- **Question:** how does the planner AI explain a scenario comparison (Tier 2), and how is it kept to the data?
- **Considered:** a separate planner module, or the same layer with the comparison as the data; a separate
  command, or `--explain` on `compare_scenario.py` (one command, one comparison); English or Japanese by default.
- **Decided (proposed by Claude Code; Taka said "go ahead" to the plan, details not yet approved):** the same layer
  and checks, plus checks on counts of outings and outing ids; a code-written summary as the fallback; `--explain`
  on the existing command; Japanese by default, as for residents (Annaka's planners). `compare()` moved into the
  engine so the command and the explanation share it. Yen amounts inside the data's text now count as data, after
  the first real call was discarded for "¥400".
- **Body changes:** goal, input and output, step 5, tests, "not in this unit". Tests were run red first (import
  error); one test was then corrected (its fake results lacked `outward.leave_home`, which `classify` reads) and one
  asked for English explicitly, since the default is Japanese.

### 2026-11-24 15:22 — Unit created; MIT Parley; checks on the answer (D-45)

- **Question:** which AI, at what cost, and how to keep the AI from adding facts?
- **Considered:** the Claude API directly (paid); MIT Parley (MIT-managed, $30 a month of free API credits for
  graduate students; low/medium-risk data only); its docs (pasted by Taka): Anthropic Messages, OpenAI Chat
  Completions and Responses formats, Claude models on Bedrock. Model cost per explanation, roughly $0.014 on Opus
  5.5, within the free credit.
- **Decided:** Parley, Claude Opus 5.5, the `anthropic` package as an optional extra, each person's own key in
  `.env` (Taka, 14:44–15:18). Code checks every time, amount, number of minutes and stop name; facts from the
  person's own question are allowed (added after the first real follow-up was discarded for repeating "12:00").
  Alex's agreement not recorded.
- **Body changes:** the whole body (new unit). The tests were written before the code but not run red first (a
  slip); one test was then corrected (it parsed the instruction after the data as JSON).

---

# 単位：説明と続けての質問（R8a〜R8c、担当者の P1）

関連：[判定の単位](r3-journey-check.md)（説明する結果）、build brief 2節（R8a〜R8c、D-45）。今の状態は README だけに書く。

## 目的

判定した外出を、使ったデータを示すか、分からないことを言いながら、ふつうのことばで説明する（R8a）。その結果とデータだけを使って続けての質問に答える（R8c）。
説明が使えないときも、結果と理由は出す（R8b）。担当者向け（P1、Tier 2）：時刻表の変更1つ（R6 のシナリオ）が参照の外出にどう効くかを説明し、質問に答える。
計算するのはコードで、AI は説明するだけ。

## 入力と出力

`src/lwd/explain/` の `explain(outing, result, ai, question=None, history=None, lang="ja", known_stops=())`。`source`（`ai` か `fixed`）、`text`、
`cited_fields`、`uncertain`、`ai_problem`（決まった文にした理由。なければ空）を返す。コマンドは英語版のとおり。

担当者（P1）：`explain_comparison(comparison, ai, question=None, history=None, lang="ja", known_stops=())`。`comparison` は
`lwd.engine.scenarios.compare` の出力（シナリオ、ラベルごとの件数、外出ごとの変更前と後の結果）。返す形は同じ。コマンドは `compare_scenario.py` に
`--explain` を付ける（英語版のとおり）。

## しくみ

1. AI に渡すのは `{"outing", "result"}` の JSON だけ（架空の外出と、公開された時刻表から計算した結果。個人情報はない）。決まり：データにあることだけを使う、
   「時刻表のうえでは行ける」と言う、足りないことは言う、JSON（`answer`、`cited_fields`、`uncertain`）で答える
2. 答えを出す前にコードが確かめる。答えに出てくる時刻（`8:13`、`8時13分`、`9時半`）、金額（`1,200円`、`¥500`）、分数、知っている停留所名は、データか本人の
   質問の中になければならない。挙げた欄はデータになければならない。そうでなければ答えを捨てる
3. 決まった文（R8b）：AI の設定がない、AI のエラー、拒否、決まった JSON でない、答えを捨てた、のどれでも、エンジンが必ず書く `reason` を、その問題と一緒に出す
4. 接続（D-45）：MIT の Parley API を Anthropic 形式で使う（`https://parley.api.mit.edu`、Bearer のキー）。公式の `anthropic` ライブラリは追加分
   （`uv sync --extra ai`）。モデルは `claude-opus-5-5`、effort は `low`。設定 `LWD_AI_API_KEY`、`LWD_AI_BASE_URL`、`LWD_AI_MODEL` は環境変数か、
   コミットしない `.env` に置き、キーは表示しない。Parley が Claude を動かす Bedrock では、答えの形の指定は守られる保証がなく、拒否されたときの自動の
   切り替えもないので、2 と 3 が大事
5. 担当者（P1、D-46）：データを `{"comparison"}` にし、担当者向けの決まり（外出は少数の架空のもので住民ではない、「判断できない」を「影響なし」と
   しない、乗客数・費用・提言は言わない）で同じ手順。確認を足す：外出の件数（`2件`、`3 outings`）は件数のどれかか外出の総数、外出の ID（`hc-001`）は
   比較の中になければならない。挙げる欄は `comparison.` で始まる。決まった文は、コードが書く要約（件数と、「変化なし」以外のラベルの外出）。データの
   文の中の金額（理由の「budget of ¥400」など）もデータとみなす（住民向けも同じ）。確かめないこと：文が外出と正しいラベルを結びつけているか

## テスト

`tests/test_explain.py`（25件。偽の AI で、ネットにはつながない）：AI なし・エラー・拒否・JSON でない答えは決まった文になる。```で囲んだ JSON も読む。データに
基づく答えは根拠と不確かな点と一緒に出す。データにない時刻・金額・分数・停留所を含む答えは捨てる。ない欄を挙げた答えは捨てる。外出そのものと本人の質問に
ある事実は使ってよい。続けての質問には同じデータと前のやりとりを付ける。AI に渡すのは外出と結果と決まりだけ。日本語か英語。キー・接続先・モデルが
なければ AI なし。本物での確認（11/24、3回）：tc-001 を日本語で説明（表示された）。「病院が12時に終わったら」という質問は、最初は質問にある 12:00 を
繰り返したので捨てられ、本人の事実を認めたあとは「データでは分からない」と答えた。hc-002 を英語で説明（表示された）。

`tests/test_explain_comparison.py`（13件）：決まった要約（英語と日本語）、AI のエラー、データに基づく答えは出す、渡すのは比較と担当者向けの決まりだけ、
続けての質問、間違った件数（日本語と英語）・比較にない外出の ID・比較にない時刻・比較の外の欄は捨てる、理由の文の中の金額はデータ、`compare` が
ラベルを数える。本物での確認（11/25）：S1 を日本語で。最初は「¥400」（tc-004 の予算で、理由の文の中にだけある）で捨てられ、直したあとは表示された：
悪化 hc-001 と tc-001、変化なし 7件、判断できない hc-005、不確かな点（変更後の帰宅時刻はない、遅れのデータはない、外出は架空）。

## 基準への担当者の質問（P2、Tier 3。D-49）

`explain_baseline(snapshot, ai, question=..., groups=None, lang="ja")` は、保存した基準（版のついた参照の外出と結果、`lwd.data.baseline`）について、担当者の
質問に答える。R9 のまとめも渡せる。AI に渡すのは `{"baseline"}`（ID、フィード、結果ごとの数、外出と結果）と、あれば `{"groups"}`。確認は P1 と同じ：外出の
ID は基準の中、件数はデータの中の数のどれか、挙げる欄は `baseline.` か `groups.` で始まる。だめなときはコードが書く結果ごとの要約。コマンドは英語版のとおり。
テストは `tests/test_explain_baseline.py`（6件）。本物での確認（11/25、地域ごとのまとめつき）：行けないのは hc-002 と hc-004 で理由つき、hc-005 は判断できない
（「バスがない」ではない）、行けない判定がいちばん多い地域は松井田、と答えた。AI は地域ごとの割合（18件中13件と31件中22件）も自分で比べた。データにない計算で、
確認では見えない。デモの保存した基準はまだ中間発表のもの（hc-001〜005）。`prepare_demo.py` で書き直せる。

## 評価（Tier 2 は [P] = 10、Tier 3 は 20。D-47）

問いは `evals/r8-prompts.json` にある：外出（住民）、シナリオ（担当者）、保存した基準への質問（基準。R9 のまとめを付けられる）。任意の質問、言語、
よい答えがすべきこと（`good_answer`、採点する人のため）、データでは答えられない問いには `must_admit_unknown`。p01〜p10 が Tier 2、p01〜p20 が Tier 3。
`scripts/run_r8_eval.py` で流すと、問いごとに AI が言ったこと（`ai_reply`、捨てたときも残す）、表示したもの、捨てた理由、空の `grade` を
`evals/results/r8-<時刻>.json` に保存する。人が `correct`・`invented`・`missing`・`wrong` で採点し、メモを書く。`--summary` で数を出す。コードは正解をつけない。
`must_admit_unknown` の問いで不確かな点が空の答えに印をつけるだけ。テストは `tests/test_r8_eval.py`（14件）。

**AI には期待値やメモを見せない。** `input_only` が、送る前に外出（と行き先）から `expected`、`reference_check`、`about` などのメタデータを取り除く。
参照の外出のファイルにはそれが入っているので、これがないと AI に答えを渡してしまう。

**採点した実行：`evals/results/r8-20261125-1128.json`**（20問、Parley の Opus 5.5、Taka が見る前の問い）：表示 19、捨てた 1（p16：AI が自分で「残りの5件」と
計算した。データにない数）、印 0。11/25 に採点（Claude Code が全問を下書きし、Taka が下書きどおりで確認）：correct 19、missing 1（p16。出た決まった文が問いに答えていない）、invented 0、wrong 0。Taka の見方：答えは正確だが「分からない」が多すぎて AI を使う意味が薄い（20問で「分からないこと」が71項目）。今は変えず、完成した画面で判断する（経緯の 17:14）。それより前の実行（11:07、11:18、11:23）は採点しない：住民の問いに、外出のファイルの期待値とメモが送られていた。
11:18 は「2時間」の不具合もあった。採点する人への点：p18 は地域ごとの割合を自分で比べている（データにない計算）。p02 と p12 は結果にある予備の便を挙げる。

## この単位でやらないこと

20問の評価（Tier 3）、画面（Alex）、質問の新しい条件で外出を判定し直すこと（エンジンをもう一度動かす必要がある）。

## 経緯

新しい順。過去の項目は書き換えない。

### 2026-11-27 14:55 — D-47 を承認。20問は下書きのまま（Taka）

- **問い：** Taka は D-47 を承認するか。20問と正解例はこのままでよいか。
- **決めたこと：** どちらもよい（Taka、14:55、「1,2,3は承認で」）。D-47 は採用（Alex は11/26に合意）。問いのファイルは「2026-11-27 に Taka が見て、下書きのまま採用」とした。Taka は D-50 も承認した（Alex の承認は未記録）。
- **本文の変更：** なし。

### 2026-11-25 17:14 — 説明は今は変えない（Taka）

- **問い：** 計算した事実をもっと渡し、「分からないこと」を短くするか（17:11 の未決）。
- **決めたこと：** しない（Taka、17:14、「結構です」）。Taka の見方を言ったとおりに記録する：「わからないばかり答えてきて意味がないなと思う」。どれくらい有効かは、完成した画面を見ないとよくわからない。
- **本文の変更：** 採点した実行の段落。

### 2026-11-25 17:11 — 実行 1128 を採点。「分からない」が多すぎる（Claude Code、Taka の依頼）

- **問い：** Claude Code が20問を判定できないか（Taka、16:52）。そのあと Taka：「AIの説明がわかりませんばかりでAIを使う意味がない」（17:11）。
- **考えたこと：** Claude Code だけで判定する（同じ系統のモデルが自分の答えを採点するのは評価にならない）か、Claude Code が下書きし Taka が迷う問を決めるか。
- **決めたこと：** Claude Code が全問を理由つきで下書きし、Taka が迷う4問（p07、p09、p12 は correct、p16 は missing）も含めて下書きどおりで確認した。結果は correct 19、missing 1、invented 0、wrong 0。
- **未決：** Taka の指摘。20問の答えに「分からないこと」が71項目ある。多くはコードが知っているのに渡していないこと（遅れたときの到着時刻、帰りの最終便、乗り換えで少し間に合わない便、時間帯の時刻）か、同じ注意（遅れのデータがない）の繰り返し。計算した事実をもっと渡し、「分からないこと」を質問に関係するものに絞るかは Taka が決める。D-45 で渡すものが変わるので、記録表の行が要る。
- **本文の変更：** 採点した実行の段落。

### 2026-11-25 11:28 — 20問。AI に期待値が送られていた。「2時間」を 2:00 と読んでいた

- **問い：** 20問を流して見つかった2つの不具合と、Tier 3 の問いのセット。
- **見つかったこと：** (1) 住民の説明が外出のファイルを丸ごと送っていて、`expected`、`reference_check`、`about` も入っていた。AI は期待値と手での確認の理由を
  見ていた（p12 が「参考のメモ」を引いた）。これまでの住民向けの本物の呼び出しすべてに当てはまる（11/24 と、11:07・11:18・11:23 の実行）。(2) 確認が
  「2時間」を時刻 2:00 と読み、正しい答えを捨てた（p11、11:18）。
- **決めたこと（Claude Code。今ある決まりを守るための直しで、新しい選択ではない）：** 送る前に `input_only` でメタデータを取り除く（住民と基準）。「N時間」は
  時刻ではない。問いを10問足した（p11〜p20：住民4、担当者2、基準4）。評価の仕組みで基準の問いも流す。採点するのは 11:28 の実行。
- **本文の変更：** 評価の節（書き直した：問いの種類、`input_only`、採点する実行）。2つの不具合のテストは、直す前に書いて失敗を確かめた。前からのテスト1件を
  変えた：問いのセットに基準の種類が入ってよい。

### 2026-11-25 11:12 — 基準への担当者の質問（P2、D-49）

- **問い：** 担当者が基準について聞くとき、AI に何を渡し、答えをどう確かめるか。
- **考えたこと：** その場で計算した参照の外出か、担当者の画面が見せる保存した版つきの基準か。R9 のまとめを渡すか。
- **決めたこと（Claude Code の提案。Taka が承認した順番の中。細部はまだ承認なし）：** 保存した基準。求めれば R9 のまとめも。P1 の確認を共有し（`_check_planner`）、
  基準の ID と数を使う。だめなときはコードが書く要約。
- **本文の変更：** P2 の節を新しく作った。「やらないこと」から P2 を外した。テストは先に失敗を確かめた（import のエラー）。

### 2026-11-25 11:08 — 評価の仕組みと最初の10問（D-47）

- **問い：** コードの確認が、確かめられる事実はすでに止めている。そのうえで R8 を [P] 問でどう評価するか。
- **考えたこと：** コードで採点する（確かめられる事実だけで、作りからして止まっている）か、人が採点するか。表示したものだけ残すか、AI 自身の答えも残すか。
- **決めたこと（Claude Code の提案。承認はまだ）：** 答えはすべて人が採点する。AI 自身の答えも残し、捨てた割合を測り、何も隠さない。下書きの10問（住民8、担当者2。
  うち5問は分からないと言うべき問い）を Taka が見直す。説明の層は `ai_reply` も返す。
- **本文の変更：** 「評価」の節を新しく作った。「やらないこと」は20問と P2 だけにした。テストは先に失敗を確かめた（import のエラー、次に問いのファイルがない）。

### 2026-11-25 11:02 — 担当者向けの比較の説明（P1、D-46）

- **問い：** 担当者向けの AI は、シナリオ比較（Tier 2）をどう説明し、データから外れないようにどうするか。
- **考えたこと：** 担当者用の別のモジュールか、比較をデータにした同じ層か。別のコマンドか、`compare_scenario.py` に `--explain` を付けるか。既定の言語は
  英語か日本語か。
- **決めたこと（Claude Code の提案。Taka は進め方に「すすめて」と言った。細部はまだ承認なし）：** 同じ層と確認に、外出の件数と ID の確認を足す。だめなとき
  はコードが書く要約。今のコマンドに `--explain`。既定は住民と同じ日本語（安中の担当者）。`compare()` をエンジンに移し、コマンドと説明で共有する。最初の
  本物の呼び出しが「¥400」で捨てられたので、データの文の中の金額もデータとみなす。
- **本文の変更：** 目的、入力と出力、しくみ 5、テスト、やらないこと。テストは先に失敗を確かめた（import のエラー）。そのあとテスト1件を直した（作り物の
  結果に `classify` が読む `outward.leave_home` がなかった）。1件は既定が日本語なので英語を明示した。
 — 単位を作った。MIT の Parley、答えの確認（D-45）

- **問い：** どの AI を、いくらで使い、AI が事実を足さないようにどうするか。
- **考えたこと：** Claude API を直接（有料）。MIT の Parley（MIT が管理、大学院生は月 $30 の API クレジットが無料。リスクが低〜中のデータだけ）。説明書（Taka が
  貼った）：Anthropic Messages、OpenAI Chat Completions と Responses の形、Claude は Bedrock で動く。説明1回は Opus 5.5 で約 $0.014 で、無料枠に収まる。
- **決めたこと：** Parley、Claude Opus 5.5、`anthropic` を追加分として入れる、キーは各自 `.env` に置く（Taka、14:44〜15:18）。時刻・金額・分数・停留所名は
  すべてコードで確かめる。本人の質問にある事実は認める（最初の本物の質問で、12:00 を繰り返して捨てられたあとに足した）。Alex の合意は記録なし。
- **本文の変更：** 本文すべて（新しい単位）。テストはコードより先に書いたが、最初に失敗を確かめる実行を飛ばした（手落ち）。そのあとテスト1件を直した
  （データの後ろの指示まで JSON として読んでいた）。
