# Life Without Driving: project instructions

Read `docs/build-brief.md` (what we build and why, and the decision register) and `docs/plan.md` (schedule, owners
and hours, and current status) before starting work. `README.md` is written for outside readers such as the
professors: what the project is, how to run it, evidence and limitations, with no internal status or history.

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
  sentence (a design change, a question, approval points, a comparison), add a row to the decision register
  (`docs/build-brief.md` §5) if it is a decision, put the detail in the **Decision log** section of the unit doc
  (`docs/units/`), and link to it from the entry. Work that belongs to no unit goes in the decision log of
  `docs/build-brief.md` or `docs/plan.md`. Create a new md file only when no existing doc fits. Don't put
  lists or details in the prompt log. Add new entries at the end and never rewrite old ones. Leave out tokens,
  passwords and personal data.
- **Unit docs have two layers.** The body is the current design: rewrite it when a decision changes it. The
  Decision log at the end lists dated entries, newest first. Each entry gives the question, what we considered,
  what we decided (or left open), and what changed in the body. Never rewrite old entries.

- **One question, one place.** Use the table in `docs/build-brief.md` §0. Do not write current status anywhere
  except the "Current status" section of `docs/plan.md`. Keep names, owners, internal history and links to
  internal documents out of `README.md`.
- **Decision register.** Every design or scope decision gets one row in `docs/build-brief.md` §5: ID, question,
  choice, status (open / accepted / superseded by D-xx), proposed by, approved by, date. Detailed history may stay
  in the unit doc's Decision log, which names the ID. A decision without a row is not a decision. Wording and
  process choices inside one document (for example, the video script) need no row.
- **Who decides.** Inside a unit, its owner decides. Anything that changes `docs/build-brief.md` needs both Taka and
  Alex; the row records who proposed and who approved. An AI tool never marks a decision accepted on its own.
- **End-of-session check.** Before finishing, the AI tool reports (1) status written outside `docs/plan.md` "Current status", and
  (2) decisions made in the session without a register row.

## Stack

Python and SQLite (to be confirmed).
