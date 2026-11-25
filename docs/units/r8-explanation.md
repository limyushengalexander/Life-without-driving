# Unit: explanation and follow-up questions (R8a–R8c)

Related: the [journey check](r3-journey-check.md) (the result being explained) and the build brief §2 (R8a–R8c,
D-45). Current status is in the README only.

## Goal

Explain one checked outing in plain language, citing the data used or saying what is uncertain (R8a); answer
follow-up questions using only that result and its data (R8c); and still show the result and its reason when the
explanation is unavailable (R8b). Code calculates; the AI only explains.

## Input and output

`explain(outing, result, ai, question=None, history=None, lang="ja", known_stops=())` in `src/lwd/explain/`.
Returns `source` (`ai` or `fixed`), `text`, `cited_fields`, `uncertain` and `ai_problem` (why the fixed sentence was
used, or empty). Command:

```
uv run --extra ai python scripts/explain_outing.py outings/tc-001.json [--question "..."] [--lang en]
```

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

## Tests

`tests/test_explain.py` (25 tests, a fake AI, no network): without an AI, AI error, refusal and non-JSON fall back to
the fixed sentence; a fenced JSON reply is read; a grounded answer is shown with its citations and uncertainty;
answers with a time, yen amount, minutes or known stop not in the data are discarded; a cited field that does not
exist is discarded; facts from the outing itself and from the person's question are allowed; follow-up questions
carry the same data and earlier turns; the AI is sent only outing and result and the rules; Japanese or English;
configuration without key, endpoint or model gives no AI. Real calls (Nov 24, 3): tc-001 explained in Japanese
(shown); a follow-up "what if the hospital ends at 12:00" first discarded for repeating 12:00 from the question,
then, after allowing the person's own facts, answered that the data do not say; hc-002 explained in English (shown).

## Not in this unit

The 10- and 20-prompt evaluations (Tier 2 and 3), the planner's explanation of a scenario comparison (Tier 2),
screens (Alex), re-checking the outing with new conditions from a question (the engine would have to run again).

## Decision log

Newest first. Old entries are not rewritten.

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

# 単位：説明と続けての質問（R8a〜R8c）

関連：[判定の単位](r3-journey-check.md)（説明する結果）、build brief 2節（R8a〜R8c、D-45）。今の状態は README だけに書く。

## 目的

判定した外出を、使ったデータを示すか、分からないことを言いながら、ふつうのことばで説明する（R8a）。その結果とデータだけを使って続けての質問に答える（R8c）。
説明が使えないときも、結果と理由は出す（R8b）。計算するのはコードで、AI は説明するだけ。

## 入力と出力

`src/lwd/explain/` の `explain(outing, result, ai, question=None, history=None, lang="ja", known_stops=())`。`source`（`ai` か `fixed`）、`text`、
`cited_fields`、`uncertain`、`ai_problem`（決まった文にした理由。なければ空）を返す。コマンドは英語版のとおり。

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

## テスト

`tests/test_explain.py`（25件。偽の AI で、ネットにはつながない）：AI なし・エラー・拒否・JSON でない答えは決まった文になる。```で囲んだ JSON も読む。データに
基づく答えは根拠と不確かな点と一緒に出す。データにない時刻・金額・分数・停留所を含む答えは捨てる。ない欄を挙げた答えは捨てる。外出そのものと本人の質問に
ある事実は使ってよい。続けての質問には同じデータと前のやりとりを付ける。AI に渡すのは外出と結果と決まりだけ。日本語か英語。キー・接続先・モデルが
なければ AI なし。本物での確認（11/24、3回）：tc-001 を日本語で説明（表示された）。「病院が12時に終わったら」という質問は、最初は質問にある 12:00 を
繰り返したので捨てられ、本人の事実を認めたあとは「データでは分からない」と答えた。hc-002 を英語で説明（表示された）。

## この単位でやらないこと

10問・20問の評価（Tier 2・3）、シナリオ比較の担当者向けの説明（Tier 2）、画面（Alex）、質問の新しい条件で外出を判定し直すこと（エンジンをもう一度動かす必要がある）。

## 経緯

新しい順。過去の項目は書き換えない。

### 2026-11-24 15:22 — 単位を作った。MIT の Parley、答えの確認（D-45）

- **問い：** どの AI を、いくらで使い、AI が事実を足さないようにどうするか。
- **考えたこと：** Claude API を直接（有料）。MIT の Parley（MIT が管理、大学院生は月 $30 の API クレジットが無料。リスクが低〜中のデータだけ）。説明書（Taka が
  貼った）：Anthropic Messages、OpenAI Chat Completions と Responses の形、Claude は Bedrock で動く。説明1回は Opus 5.5 で約 $0.014 で、無料枠に収まる。
- **決めたこと：** Parley、Claude Opus 5.5、`anthropic` を追加分として入れる、キーは各自 `.env` に置く（Taka、14:44〜15:18）。時刻・金額・分数・停留所名は
  すべてコードで確かめる。本人の質問にある事実は認める（最初の本物の質問で、12:00 を繰り返して捨てられたあとに足した）。Alex の合意は記録なし。
- **本文の変更：** 本文すべて（新しい単位）。テストはコードより先に書いたが、最初に失敗を確かめる実行を飛ばした（手落ち）。そのあとテスト1件を直した
  （データの後ろの指示まで JSON として読んでいた）。
