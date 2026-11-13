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
- **Log every prompt.** Add each prompt given to an AI tool to `docs/prompt-log.md`: the date and time, the
  original text, an English translation (or a Japanese one if the original is English), and one line on what was
  done. Add new entries at the end and never rewrite old ones. Leave out tokens, passwords and personal data.

## Stack

Python and SQLite (to be confirmed).
