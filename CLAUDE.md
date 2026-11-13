# Life Without Driving: project instructions

Read `docs/build-brief.md` (what we build) and `docs/plan.md` (what this meeting covers) before starting work.

## Rules

- **Code calculates; AI explains.** Journey results come from code. AI must not invent timetables, fares or bookings.
- **Never treat missing data as zero or as "no service".** Report it as unknown.
- **Say "works by the published timetable", not "works".** A result is not a guarantee, and on-demand eligibility
  does not mean a booking is available.
- **Keep layers separate.** Only the data layer reads from or writes to storage.
- **Work in small units.** State the input and output, write the test first, and propose a plan before changing code.
- **Check against hand-checked cases.** Never hard-code an expected answer to make a test pass.
- **Keep secrets out of the repo.** Never commit tokens or `.env` files.
- **Don't commit downloaded transport data** until its redistribution terms are checked. Commit the scripts that
  fetch it instead.
- **Store no real personal data.**
- **Record outside material.** List external code, data and models in the README.
- **Log every prompt.** Add each prompt given to an AI tool to `docs/prompt-log.md`: the date and
  time (Boston; the exact time the prompt was sent, taken from the clock or the session record, never estimated or
  rounded), the prompt **word for word** (summarise only if it is very long, and say it is a summary), a translation into the
  other language (English or Japanese), and one short sentence on what was done. If the work needs more than one
  sentence (a design change, a question, approval points, a comparison), write it in the **Decision log** section
  of the unit doc (`docs/units/`), and link to it from the entry. Work that belongs to no unit goes in the decision
  log of `docs/build-brief.md` or `docs/plan.md`. Create a new md file only when no existing doc fits. Don't put
  lists or details in the prompt log. Add new entries at the end and never rewrite old ones. Leave out tokens,
  passwords and personal data.
- **Unit docs have two layers.** The body is the current design: rewrite it when a decision changes it. The
  Decision log at the end lists dated entries, newest first. Each entry gives the question, what we considered,
  what we decided (or left open), and what changed in the body. Never rewrite old entries.

## Stack

Python and SQLite (to be confirmed).
