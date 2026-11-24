# Unit: journey check (R2, R3, R4)

Related: the [reference audit](midpoint-reference-checks.md) and the [workspace unit](midpoint-workspaces.md),
which defines version 1 validation, source provenance, roles and the map. The command, confirmed resident requests
and the stored planner baseline use the same engine. Earlier approval discussions below remain historical.

## Goal

Given one outing, check in code whether it works by the published timetable: outward journey, time at the
destination, return journey (R3). Return one result with its reason (R4).

## Input (R2)

```json
{
  "outing_id": "hc-001",
  "date": "2026-11-17",
  "origin": "みのりが丘３番街",
  "destinations": [{ "stop": "ベイシアモール入口", "activity_min": 60 }],
  "earliest_departure": "09:00",
  "return_deadline": "13:00",
  "walk_home_min": 0,
  "walk_dest_min": 0,
  "max_transfers": 0
}
```

- `origin` and `stop` are stop names as written in the timetable. A name can cover several stop poles.
- Stops are identified by name, not by ID. Screens offer a list of stops rather than free typing. See the
  [Decision log](#decision-log) (Nov 13, 16:51–16:58).
- `destinations` is a list. The class version uses one destination.
- Outings are kept as JSON files in `outings/`, one file per outing. A file may add `about`: who the outing is for,
  why each value was chosen, and the hand-checked result. The engine ignores it. This is the start of the test
  outing set (R5).
- `max_transfers` is 0 (direct buses only) or 1 (one change of bus, at any stop with the same name; D-42). Any
  other value gives `unable_to_determine`, never silently ignored.
- `appointment` (optional, on the destination, "HH:MM"): the outward journey must reach the stop by the appointment
  minus `walk_dest_min`, and the activity starts at the appointment (D-41, D-42). Without it, the activity starts on
  arrival. It suits anything with a fixed start: a clinic, a class, a booking, meeting someone.
- `budget_yen` (optional, whole yen): checked against the cheapest published way to pay for the whole outing, cash
  or a day pass that covers every bus used (D-43). Without it the fare is shown but not checked.
- Walking is two numbers of minutes, given by the person or the outing file, not calculated. Default 0 each. In the
  class version the screen offers 0 / 5 / 10 / 15 for each.
  - `walk_home_min`: home ↔ start stop.
  - `walk_dest_min`: destination stop ↔ destination.

  Each is used going and coming back, since it is the same path in reverse. The old `max_walk_min` and `walk_min` are
  no longer used; a value other than 0 gives `unable_to_determine` so it is never silently ignored.

## Output (R4)

Same shape as the build brief. With `max_transfers: 0` the result has exactly this shape (unchanged by R3a):

```json
{
  "outing_id": "hc-001",
  "status": "works_by_timetable",
  "reason_code": "ok",
  "reason": "...",
  "outward": { "trip_id": "...", "leave_home": "09:18", "depart": "09:18", "arrive": "09:47" },
  "activity": { "start": "09:47", "end": "10:47" },
  "return": { "trip_id": "...", "depart": "12:07", "arrive": "12:28", "home": "12:28" },
  "assumptions": { "walk_home_min": 0, "walk_dest_min": 0, "max_transfers": 0 },
  "data_version": "<feed_id> <feed_version>"
}
```

With `max_transfers: 1`, `outward` and `return` also carry `legs` (each bus: route, trip, boarding stop and time,
alighting stop and time, pole IDs), `transfers` (stop, arrival, departure, `wait_min`, `min_transfer_min`,
`walk_m`; empty for a direct bus) and `backup` (the next option if the connection is missed, with `in_time`: still
by the appointment going out, or by the deadline coming back; `null` for a direct bus or when there is none). The
result also has `notes`, which always says that no delay data are published. Example: `outings/tc-001.json`.

When both journeys are found, the result has `fare` (R3c, D-43), whatever `max_transfers` is: `outward_yen`,
`return_yen`, `total_yen` (adult cash, per boarding; `null` when any bus has no published fare, with
`unknown_routes`), `basis`, `day_pass` (name, price, source, `cheaper`; `null` when no pass covers every bus) and
`notes` (lower fares for children and disability certificates).

| status | reason_code | When |
|---|---|---|
| `works_by_timetable` | `ok` | Outward and return journeys exist and the return arrives by the deadline |
| `no_suitable_journey` | `no_service_on_date` | No bus runs on that date |
| `no_suitable_journey` | `no_outward_trip` | No bus (direct, or with one transfer if allowed) from the origin reaches the destination after the earliest departure |
| `no_suitable_journey` | `arrives_after_appointment` | Buses exist, but none reaches the destination in time for the appointment |
| `no_suitable_journey` | `return_after_last_departure` | The last bus back leaves before the activity ends |
| `no_suitable_journey` | `return_after_deadline` | A bus back exists, but it arrives after the deadline |
| `no_suitable_journey` | `over_budget` | The journeys work, but the cheapest published way to pay is over `budget_yen` |
| `no_suitable_journey` | `no_return_trip` | No bus (direct, or with one transfer if allowed) goes from the destination back to the origin that day |
| `unable_to_determine` | `unknown_stop` | A stop name is not in the timetable |
| `unable_to_determine` | `date_outside_timetable` | The date is outside the timetable's valid dates |
| `unable_to_determine` | `missing_time` | A needed stop time is missing in the data |
| `unable_to_determine` | `fare_unknown` | The journeys work and a budget is given, but a bus has no published fare |
| `unable_to_determine` | `missing_location` | The only connections need a walk between two poles, and a pole has no location in the data |
| `unable_to_determine` | `unsupported_input` | The input asks for something this version cannot do (more than one transfer, `max_walk_min` or `walk_min`, negative walking) |

## How it works

1. The data layer loads the trips that run on the date, each with its stops in order, and each pole's location
   (`src/lwd/data/timetable.py`).
2. The engine (`src/lwd/engine/journey.py`) uses only that, never the database.
3. Journeys: a direct ride on one trip, or (with `max_transfers: 1`) two trips joined at a stop with the same name. A
   connection counts when arrival + minimum ≤ departure; minimum = walk between the two poles (straight line, 80 m
   per minute, rounded up) + 2 minutes (D-38, D-39). A pole without a location is never treated as 0 m: such
   connections are left out, and if nothing else works the result is `missing_location`. A trip may pass the same
   stop twice (loop routes).
4. Choice (D-40): the earliest arrival; then the latest departure; then the latest boarding of the last bus; then
   fewer buses. The backup is the best journey with the same first bus and a later second bus.
5. Outward: departing no earlier than `earliest_departure` + `walk_home_min`, and (with an appointment) arriving by
   the appointment − `walk_dest_min`. `leave_home` = departure − `walk_home_min`.
6. Activity: starts at arrival + `walk_dest_min`, or at the appointment if that is later; ends `activity_min` later.
7. Return: departing no earlier than the activity end + `walk_dest_min`, with `home` = arrival + `walk_home_min` by
   the deadline.
8. Fare (D-43): each boarding adds its route's fare. The data layer reads it from `fare_attributes` and
   `fare_rules`, only when it is a simple flat fare (JPY, `transfers = 0`, no origin, destination or zone
   condition); anything else is unknown, never ¥0. Day passes come from `data/fare_passes.json`, hand-entered with a
   source, matched to the feed by its source URL. The fare never changes which journey is chosen.
9. The command (`scripts/check_outing.py`) reads the outing file and opens the database through the data layer
   (`src/lwd/data/outings.py`, `open_database` and `feed_ids` in `timetable.py`), then calls the engine. It uses the
   only feed in the database, or `--feed-id` when there is more than one.

With `max_transfers: 0` the reasons still say "No direct bus…", so a journey that needs a change is not reported as
"no bus".

## Run

```
uv run python scripts/check_outing.py outings/hc-001.json
```

Prints the result JSON, a blank line, then plain lines (status, reason, outward, activity, return, assumptions,
data). Output is in English. Any result exits 0; the command exits 2 only when it cannot run (no database, unreadable
outing file, unclear feed).

## Tests

- Small test feed: works; return after the deadline; holiday; unknown stop; missing time; no outward trip.
- Hand-checked outings on the real An-bus data (skipped if the data has not been downloaded):
  1. Tue Nov 17: Minorigaoka 3-bangai 09:18 → Beisia Mall entrance 09:47, 60 min, back on the 12:07 → 12:28
     (the 10:25 trip skips the mall). **works_by_timetable**.
  2. Sat Nov 14: 15:58 → 16:27, 60 min, no later trip to the mall on Saturdays.
     **no_suitable_journey / return_after_last_departure**.
- Walking (`tests/test_journey.py`): home-side walking shifts leaving and getting home; destination-side walking
  shifts the activity only; the walk to the stop can miss the bus; the walk home can miss the deadline; the walk back
  to the stop can miss the last bus; transfers, `max_walk_min`, `walk_min` and negative walking are refused. On the real data, hc-001 with
  5 minutes each way (hand-checked by Taka and Alex on Nov 18): 09:18 → 09:47, shop 09:52–10:52, 12:07 → 12:28,
  home 12:33. **works_by_timetable**.
- The command (`tests/test_check_outing.py`): a working outing exits 0; an unknown stop is a result, not an error;
  a missing database exits non-zero with a message; the files in `outings/` match the hand-checked tests; the two
  hand-checked outings run through the command on the real data.
- Transfers and appointments (`tests/test_transfers.py`, a made-up day built in memory): exactly 2 minutes connects
  and 1 minute does not; poles about 100 m apart need 4 minutes; a missing pole location is unknown, not 0 m; equal
  arrivals prefer the later departure; a loop bus is boarded the second time it passes; a direct bus is still found;
  the backup and whether it is in time; the no-delay note; `max_transfers` 0 does not transfer and 2 is refused; the
  activity starts at the appointment; arriving late is `arrives_after_appointment`, counting the walk from the stop;
  `appointment` is validated. On the real data, `outings/tc-001.json` (hand-checked by Taka on Nov 24): Wed Nov 25,
  遠丸団地 8:13 → 安中駅 8:18, LL 8:20 → 碓氷病院前 8:33 (backup MS 8:25 → 8:39), appointment 9:00–10:30, MS 11:47 →
  安中駅 12:05, KS 12:10 → 遠丸団地 12:13; missing the KS 12:10 means 14:13, after 13:00. **works_by_timetable**.
- Fares (`tests/test_fares.py`): a direct round trip is two fares and each transfer another; a route without a
  published fare (or missing from the list) is unknown, not ¥0; no fare without a journey; the day pass is shown,
  said to be cheaper or not, and not offered unless it covers every bus; the budget at the cheapest way to pay
  works, one yen less is `over_budget`, cash only without a pass, `fare_unknown` with an unknown fare; `budget_yen`
  is validated; the data layer reads fares per route, passes for this feed only, and no fare tables as unknown. On the
  real data: tc-001 ¥600 + ¥600 = ¥1,200, day pass ¥500 (cheaper); hc-001 ¥300 + ¥300 = ¥600.

## Not in this unit

Calculated walking from home or to the destination (from locations; ODPT version), more than one transfer, opening
hours (an activity window), more than one destination in a day, on-demand, screens. Child and disability fares,
monthly passes and taxi vouchers (shown only as notes or not at all).

## Decision log

Newest first. Old entries are not rewritten.

### 2026-11-24 14:03 — tc-001 fare checked; budget against the day pass confirmed (D-43)

- **Question:** (1) is tc-001's expected fare right? (2) may the budget be compared with the day pass as well as cash?
- **Considered:** (1) the city's page (2441): adult ¥300 per boarding, one-day pass ¥500, no transfer discount; tc-001
  uses four buses (KS 8:13, LL 8:20, MS 11:47, KS 12:10), so ¥1,200 in cash or ¥500 with the pass. (2) Example: a
  ¥600 budget is over in cash (¥1,200) but within it with the pass (¥500), which is sold on the bus.
- **Decided (Taka):** (1) correct; recorded in `outings/tc-001.json`. (2) Yes, as built.
- **Body changes:** none (the body already describes this); the D-43 register row names the budget rule.

### 2026-11-24 13:53 — Fares and budget built (R3c, D-43)

- **Question:** build R3c as decided in D-43.
- **Considered:** tests first (`tests/test_fares.py`, 21 tests, run red before the code). One choice made while
  building, within D-43: the budget is compared with the cheapest published way to pay (cash, or a day pass covering
  every bus), since a resident can buy the pass on the bus; without a pass, cash. Taka to confirm.
- **Decided:** built. The local database had been imported before fares were read, so the real-data checks first
  reported the fare as unknown (correct behaviour); re-importing the same feed file (`fetch_gtfs.py --from-disk`,
  same SHA256) added the fare tables. 185 tests pass. tc-001's expected fare (¥1,200 cash, ¥500 pass) was written by
  Claude Code from the city's page and awaits Taka's check.
- **Body changes:** Input (`budget_yen`), Output (`fare`, `over_budget`, `fare_unknown`), How it works (step 8),
  Tests, Not in this unit.

### 2026-11-24 13:38 — R3a and appointment times built; one more tie-break (D-40, D-42)

- **Question:** on the real data the backup for the Tomaru Danchi return came out as boarding the KS at 13:58, not
  14:10. The 13:35 KS calls at Annaka Station twice (13:58, and 14:10 after the Itahana loop); both arrive at 14:13
  and both start from the hospital at the same time, so D-40 could not tell them apart.
- **Considered:** leave the tie to the order of the data; or prefer the latest boarding of the last bus, which keeps
  to D-40's aim of the shortest time on the way. This rule was found because the hand-checked answer said 14:10, so
  Taka was asked to decide it explicitly rather than accept it as a test fix.
- **Decided (Taka, unit owner):** add the tie-break: after earliest arrival and latest departure, the latest boarding
  of the last bus; then fewer buses.
- **Body changes:** Input, Output, How it works, Tests and "Not in this unit" rewritten for transfers and
  appointment times. Tests: 164 pass (19 new in `tests/test_transfers.py`); `test_journey.py`'s "transfers are not
  supported yet" became "more than one transfer is not supported" (D-42).

### 2026-11-24 13:26 — R3a plan approved; Tomaru Danchi times hand-checked (D-42)

- **Question:** the input and output for transfers and appointment times, and the human check of the Tomaru Danchi
  case.
- **Considered:** the plan proposed at 12:57 (input `appointment` and `max_transfers` 0 or 1; minimum transfer time
  per D-38 and D-39; selection per D-40; missing pole coordinates reported as unknown, never as 0 m; outputs
  `legs`, `transfers`, `backup`; tests first on a made-up timetable, then the real case).
- **Decided (Taka, unit owner):** the plan, including the name `appointment`, transfers at any stop with the same
  name, and the reason code `arrives_after_appointment`. Taka checked every time on the sheet against the city's
  timetable PDFs (KS 21624, LL 21625, MS 21627 and 21628, all "as of June 1, 2026"): outward KS 8:13 → Annaka
  Station 8:18, LL 8:20 → 碓氷病院前 8:33 (backup MS 8:25 → 8:39); appointment 9:00–10:30; return MS 11:47 → 12:05,
  KS 12:10 → Tomaru Danchi 12:13; if the KS 12:10 is missed, the next reaches home at 14:13, after 13:00. The
  column and row pointers were added by Claude Code and are not part of the human check (Taka).
- **Body changes:** none yet; the body is updated when R3a is built.

### 2026-11-24 12:51 — Which journey to choose with a transfer (D-40)

- **Question:** in the Tomaru Danchi hand-check sheet, the return listed the first buses after leaving the hospital
  (MS 10:57 → Annaka Station 11:15, then a 55-minute wait for the KS 12:10). Taka asked whether the journey with the
  shortest travel and transfer time should be chosen instead.
- **Considered:** the direct-bus engine already picks the earliest arrival and, among equal arrivals, the latest
  departure (`_earliest` in `src/lwd/engine/journey.py`). For this return every option reaches Tomaru Danchi at
  12:13, and the latest departure is MS 碓氷病院前 11:47 → Annaka Station 12:05, then KS 12:10 (5-minute wait).
- **Decided (Taka, unit owner):** the same rule for journeys with a transfer: earliest arrival at the end stop, then
  latest departure. Other candidates are used only as the backup if a connection is missed (D-38).
- **Body changes:** none yet; R3a's output will include it when built.

### 2026-11-24 11:55 — Walking speed for transfers: 80 m per minute (D-39)

- **Question:** D-38 left the walking speed between poles open. What speed, from what source?
- **Considered:** the real-estate advertising code's enforcement rules, Article 9(9): 80 m of road distance per
  minute, part-minutes rounded up (text read); MLIT's urban-structure indicators (walking catchments of 800 m and
  500 m for older people, no speed); a 1.0 m/s pedestrian-signal value (seen only as a citation, not checked);
  Seino et al., PLoS ONE 2014 (Japanese aged 65+, usual gait 0.92–1.39 m/s by age and sex; 80+ means 0.92–1.16 m/s);
  Bohannon 1997 and 2011; OpenTripPlanner (`walkSpeed` 1.33 m/s in v2.4, `transferSlack` 2 minutes). Google does
  not publish its walking speed.
- **Decided:** 80 m per minute by default; 1.0 m/s as an option for older users. Straight-line distance between
  poles from the feed coordinates, with no detour factor (none sourced), so walks may come out short. Taka agrees;
  Alex agrees (relayed by Taka), so D-39 is accepted. The Tomaru Danchi case is not affected: Annaka Station is one pole (0 m).
- **Body changes:** none yet; R3a's input and output will include it when built.

### 2026-11-20 18:04 — Minimum transfer time revised: walking between poles + 2 minutes (D-38)

- **Question:** is 0 minutes (decided at 17:55) usual? How do journey planners set it?
- **Considered:** GTFS (`transfers.txt` optional; `min_transfer_time` in seconds); Google, which estimates per stop
  pair when the feed gives none (method not published); OpenTripPlanner, whose `transferSlack` defaults to 120 s;
  Japanese route apps, where the user picks a transfer pace (Jorudan's "余裕を持つ"). The feed: same-name pole pairs
  are 13 m apart at the median and about 110 m at most; Annaka Station is one pole. No historical or real-time
  delay data are published for An-bus.
- **Decided:** minimum transfer time = walking between the two poles + 2 minutes; a connection counts when
  arrival + minimum ≤ departure. The result shows the waiting time, the next option if the connection is missed,
  and that no delay data exist. Walking speed and its source are still open (Taka; Alex not recorded). Supersedes
  the 17:55 entry. For the Tomaru Danchi case: 0 m + 2 minutes, so 08:18 → the 08:20 LL connects; the backup is the
  08:25 MS (arrive 08:39).
- **Body changes:** none yet; the R3a input and output will include this when built.

### 2026-11-20 17:55 — Minimum transfer time: 0 minutes, gap shown (D-38)

- **Question:** how many minutes must a transfer allow? A fixed 3 minutes was suggested without a source.
- **Considered:** the feed: `transfers.txt` exists but is empty (header only), so no minimum transfer time is
  published in it; all four routes use the same Annaka Station pole (`8_01`). Why the file is empty is not known.
  Whether the city publishes transfer guidance elsewhere (for example in the timetable PDFs) is not checked.
- **Decided:** 0 minutes: a connection counts when the arrival is no later than the departure by the timetable. The
  result shows the waiting time at each transfer. Revisit with a source if delays or separate poles matter (Taka and
  Alex).
- **Body changes:** none yet; the R3a input and output will include this when built.

### 2026-11-20 17:47 — First transfer case chosen (D-38)

- **Question:** which outing should be the first hand-checked case for transfers (R3a)?
- **Considered:** Itahana Kominkan → Annaka Station → Matsuida Hospital (rejected: few people set out from a
  community hall at 8:22); Shimo-Isobe Sazanka Town → Annaka Smile Park → Taguchi Clinic (return not checked);
  Tomaru Danchi → Annaka Station → Usui Hospital.
- **Decided:** Tomaru Danchi → Usui Hospital entrance on a weekday, 9:00 appointment of 60 minutes (Taka). No direct
  bus either way. Candidate times computed from the GTFS by Claude Code, **not a hand check**: KS 08:13 → Annaka
  Station 08:18; LL 08:20 → Usui Hospital entrance 08:33 (2-minute transfer) or MS 08:25 → 08:39; back RL 10:04 or
  MS 10:05 → Annaka Station 10:23–10:25; KS 10:48 → Tomaru Danchi 10:51. To check against the KS, LL, MS and RL PDFs,
  including whether "Annaka Station" is the same pole for each route. Open: the minimum transfer time (for example
  3 minutes). Not a held-out case.
- **Body changes:** none yet (the outing file is written after the hand check).

### 2026-11-20 17:13 — Status moved out of the body (D-35)

- **Question:** under the new rule, current status is written only in README.md. What happens to the status in
  this body?
- **Decided:** moved to README.md ("Status by unit"); the body keeps the design. The removed text, kept here
  word for word:

  > **Status (Nov 19):** direct-bus whole-outing engine, with separate supplied walking durations at home and
  > destination. The two original human-checked cases are retained and the [reference audit](midpoint-reference-checks.md)
  > adds three source-checked cases awaiting human confirmation. CLI, confirmed resident requests and the stored
  > planner baseline use the same engine. The [workspace unit](midpoint-workspaces.md) defines version 1 validation,
  > source provenance, roles and the map. Earlier approval discussions below remain historical; this body describes
  > the current midpoint slice. Transfers, appointment windows and fares remain final-delivery work.
- **Body changes:** status sentences removed or replaced by pointers to README.md and the files' own records.

### 2026-11-18 22:06 — Approval point 2b, only the first failing reason, for the midpoint video (decided for now)

- **Question:** the engine checks the outward trip first and stops at the first problem, so a failed outing shows
  one reason even when there are more (Nov 13 approval point 2b). Do we say so in the video?
- **Considered:** A, keep it in Risks as one sentence (honest; matters for planners and for counting reasons in R6).
  B, leave it out and use the 30 seconds for bigger risks.
- **Decided:** A for now (Taka). Whether the engine should report every reason stays open, for Nov 20.
- **Body changes:** none here. The Risks row in `docs/midpoint-video.md` now has the sentence; the same row no
  longer says "no walking time yet" (walking minutes are now given, not calculated).

### 2026-11-18 21:10 — Walking split into home side and destination side (decided and built)

- **Question:** one `walk_min` was used for all four walks. Going and coming back being equal is fine (same path in
  reverse), but the home side and the destination side were forced to be equal: someone may live 10 minutes from
  the stop while the mall entrance is next to its stop.
- **Considered:** A, keep one field (simplest; cannot show that case). B, two fields, `walk_home_min` and
  `walk_dest_min`, each used both ways. Different times going and coming back (a slope) were left for calculated
  walking in the ODPT version.
- **Decided:** B (Taka, 21:08), before pushing W1. This replaces "one walking field" in the 17:51 entry. The old
  `walk_min` (never pushed) is refused like `max_walk_min`. The resident page has two selects, 0 / 5 / 10 / 15 each.
  The hand-check (5 and 5) still holds. 51 tests pass, including a web test with 10 at home and 0 at the mall
  (leave 09:08, 09:18 → 09:47, shop 09:47–10:47, 12:07 → 12:28, home 12:38; worked out from the hand-checked
  times, not separately checked against the PDF).
- **Body changes:** Input, Output (example), the reason table, How it works (3–5), Tests.

### 2026-11-18 19:15 — Walking time built (done)

- **What:** as decided at 17:48 and 17:51. `walk_min` (given minutes, both ends) replaces `max_walk_min`; transfers,
  `max_walk_min` and negative walking give `unable_to_determine` / `unsupported_input` (closes gap 1b). The result
  adds `outward.leave_home` and `return.home`. The resident page offers 0 / 5 / 10 / 15. 48 tests pass, including
  hc-001 with 5 minutes each way against the hand-checked times.
- **Body changes:** Input, Output (example and the new reason), How it works (3–5), Tests, Not in this unit.

### 2026-11-18 18:23 — hc-001 with 5 minutes of walking, hand-checked (done)

- **What:** Taka and Alex checked hc-001 with 5 minutes of walking at each end against the city's KS timetable PDF:
  09:18 → 09:47, in the shop 09:52–10:52, back at the stop 10:57, no bus home until 12:07, 12:07 → 12:28, home 12:33,
  before 13:00: works by the timetable. Recorded in `outings/hc-001.json` as the expected answer for the walking test.
- **Note:** the times had been shown as an example before the check; the PDF confirmed them, including that no bus
  leaves between 10:57 and 12:07.
- **Body changes:** none (the walking test comes with the walking code).

### 2026-11-18 17:51 — Walking input for the class version (decided)

- **Question:** with walking minutes added (17:48, option A), the resident would enter two clock times and three or
  four durations. Too many for an older resident on a phone?
- **Decided:** one walking field, chosen from 0 / 5 / 10 / 15 minutes, used at both ends (home → start stop, and
  destination stop → destination). No separate "manageable walking" limit in the class version; it comes back with
  calculated walking (B) in the ODPT version. The resident enters: leave after, home by, time at the destination,
  walking minutes. Test outings write the walking minutes in their files.
- **Proposed for the input format (to confirm when building):** `walk_min` on the outing replaces `max_walk_min`, so no
  field is silently ignored. When to build it is still open.
- **Body changes:** none yet.

### 2026-11-18 17:48 — Walking time: given minutes now, calculated later (decided)

- **Question:** walking time is zero (Nov 13 approval point 1). Can we add it while outings start and end at stops?
- **Considered:** A, given walking minutes at each end (home → start stop, destination stop → destination), shifting
  the times; no map data needed, shown as an assumption. B, walking calculated from locations: needs home and
  destination locations and pedestrian data (HokoNavi is listed in the ODPT plan, but its Annaka coverage is not
  checked; OpenStreetMap plus a routing tool would be outside material); also allows walking between stops for
  transfers.
- **Decided:** A for the class version. B later, for the ODPT version, after checking whether the walking data covers
  Annaka. When to build A, and its exact input fields, are still to approve.
- **Body changes:** none yet.

### 2026-11-18 16:57 — Why the times in the two hand-checked outings (decided)

- **Question:** why 09:00 / 13:00 and 15:30 / 20:00 (Nov 13 approval point 3, open since 16:55)?
- **Decided:** for an older resident who has stopped driving. Outing 1: a morning shop, home by lunch. Outing 2: an
  afternoon shop, home by evening; it fails because the last bus back leaves before the shop is done. The values
  stay as they are.
- **Body changes:** none. `about.why_values` in both outing files.

### 2026-11-18 16:55 — Who the two hand-checked outings are for (decided; times still open)

- **Question:** who are the two hand-checked outings for (Nov 13 approval point 3)?
- **Decided:** an older resident who has stopped driving, going shopping. Both outings.
- **Open:** why 09:00 / 13:00 (outing 1) and 15:30 / 20:00 (outing 2).
- **Body changes:** none. `about.who` in `outings/hc-001.json` and `hc-002.json`.

### 2026-11-18 16:52 — Command-line check built (done)

- **What:** the command, the outing files and the "No direct bus" wording, as decided at 16:24. 21 tests pass. The
  two hand-checked outings run through the command on the real data and match.
- **Body changes:** Status; Input (outing files); Output table (direct bus); How it works (step 6 and the wording);
  new Run section; Tests.

### 2026-11-18 16:24 — Command-line check approved (decided, in the Nov 18 meeting)

- **Question:** approve the Nov 17 draft (below) and its three open points.
- **Decided:** the draft as written. Folder name `outings/`. Output in English only. The wording "No bus goes…"
  becomes "No direct bus goes…" for the outward and return reasons, until transfers exist. The command uses the only
  feed in the database, or `--feed-id` when there is more than one.
- **Note:** a Japanese screen later is not blocked. The result carries `status`, `reason_code`, times and stop names,
  so a screen can fill a Japanese template per reason code, written in code. The screen language is still open
  (Nov 13 approval points).
- **Body changes:** to follow once the code passes its tests.

### 2026-11-17 — Draft: run one outing from the command line (open, to approve on Nov 18)

Drafted before the Nov 18 meeting so the meeting can start from approval. No code written.

- **Question:** the engine is only called from the tests. How do we run one outing on the real data and show the
  result, for the midpoint demo?
- **Proposal:**
  - **Input:** an outing file in JSON, in the R2 format above. One file per outing in a new folder `outings/`
    (our own data, so it can be committed). Each file also says who the outing is for and why each value was
    chosen, so a reviewer can check the values without reading code. This is the start of the test outing set (R5).
    First files: `outings/hc-001.json` and `outings/hc-002.json`, the two hand-checked outings.
  - **Command:** `uv run python scripts/check_outing.py outings/hc-001.json` (optional `--db`, default
    `data/lwd.sqlite`).
  - **Output:** the result JSON in the build-brief shape, then a few plain lines: status, reason, outward bus,
    activity, return bus, assumptions, data version. Exit code 0 for any result, including
    `no_suitable_journey` and `unable_to_determine` (a result is not an error). Non-zero only when the command
    cannot run (no database, unreadable file).
  - **Layers:** reading the outing file goes in the data layer (`src/lwd/data/outings.py`). The script only
    connects the data layer and the engine. The engine is unchanged.
- **Tests (written first):**
  1. On the small test feed, an outing that works prints `works_by_timetable` and exits 0.
  2. An outing with an unknown stop prints `unable_to_determine` and still exits 0.
  3. A missing database gives a clear message and a non-zero exit.
  4. Reading `outings/hc-001.json` gives the same outing as the hand-checked test, so the files and the tests
     cannot drift apart.
- **Not in this step:** showing the data retrieval date (R7, to Nov 20), screens, more than the two outings.
- **To decide on Nov 18:** the folder name `outings/`; whether the plain lines are English or Japanese; whether the
  `reason` wording "No bus goes…" becomes "No direct bus goes…" before the demo (from the Nov 13 approval points).

**Decided:** nothing yet. **Body changes:** none yet.

### 2026-11-13 16:59 — Approval points for the first version (open)

The code was written before the plan was approved (pointed out at 16:45). These are the points to approve, as given in chat at
16:59.

1. **No transfers, no walking.** What it means now: the origin and the destination must be on the same bus trip,
   and the home and the shop are both right at the stop.
   - **"No bus" may really mean "no direct bus".** An outing that needs a change of route (for example KS to MS at
     Annaka Station) comes back as `no_outward_trip`, and its reason says "No bus goes from…". That overstates the
     failure. Should the reason say "No direct bus" until transfers exist?
   - **Walking time is zero.** Real outings take a few minutes on foot at each end, so results are optimistic.
     Fine for the midpoint, or should we add a simple fixed walk time (for example, minutes given in the outing)
     now?
   - **A gap:** the input has `max_walk_min` and `max_transfers`, but the engine ignores any value other than 0
     without saying so. Should it return `unable_to_determine` (or refuse the input) when they are not 0?
   - **When to add transfers:** before the class final, or in the ODPT version?
2. **How result reasons are split.** There are 3 statuses and 9 reason codes (see Output).
   - **Are these the conditions we want to name?** The P2 idea is to name the condition that stops an outing. The
     codes map to "last bus too early" (`return_after_last_departure`), "deadline too tight"
     (`return_after_deadline`), "no service that day" and so on. These are what the scenario comparison (R6) will
     count. Is anything missing, such as "first bus too late"?
   - **Only the first failure is reported.** The outward journey is checked first. If both outward and return
     fail, we only see the outward reason.
   - **Missing times.** If a usable bus exists, we answer even if another trip has missing times. We only answer
     `unable_to_determine` when nothing usable is left and a trip with missing times might have worked. OK?
   - **Sunday and holidays** count as `no_suitable_journey` (the data says no bus), not `unable_to_determine`. OK?
   - **Which bus is chosen.** Outward: the earliest arrival after the earliest departure. Return: the earliest
     arrival home. Is that the journey a resident would pick?
   - **Language.** Reason text is English with Japanese stop names. Which language do the screens use?
3. **Earliest departure and return deadline in the two hand-checked outings.** What we checked by hand were the
   bus times. The conditions were chosen by the AI: outing 1 leaves after 09:00 and must be home by 13:00; outing 2
   leaves after 15:30 and must be home by 20:00.
   - **These values decide the answer.** With a deadline of 12:00, outing 1 would fail (`return_after_deadline`).
   - **Are they realistic?** For example, an older resident shopping in the morning and home by lunch. We should
     agree on who the outing is for, and write it down.
   - **Where they are recorded.** Right now the values are only in the test code. They should go into the test
     outing set (R5) with the reason for each value, so a reviewer can check them without reading code.
   - **The dates.** Tue Nov 17 and Sat Nov 14 fall in the current timetable (valid to Mar 31, 2027). If the city
     changes the timetable, the expected answers have to be checked again.

**Recommended to fix soon** (after approval): the silent ignoring of values other than 0 (it can report a wrong
result as "works"), and rewording to "no direct bus" (it overstates the failure).

**Decided:** nothing yet. **Body changes:** none yet.

### 2026-11-13 16:51–16:58 — Identify stops by name or by ID (decided)

- **Question:** are stop names unique?
- **Found:** not per stop pole (167 poles, 89 names; most names have 2 poles, one per direction). But in the An-bus
  feed every name is one place: poles with the same name are at most 113 m apart.
- **Options:** move to stop IDs (the number before "_" in `stop_id`), or keep names.
- **Decided:** keep names, because we only build for Annaka. Revisit if we add a feed from another area, or a feed
  whose names clash. Screens offer a list of stops instead of free typing (names use full-width digits, e.g. ３).
- **Body changes:** Input (R2), the bullet on stop names.

---

# 単位: 外出の判定（R2、R3、R4）

関連：[照合記録](midpoint-reference-checks.md)と、版1の検証・出典・権限・地図を決める[画面の単位](midpoint-workspaces.md)。
コマンド・確認済みの住民の入力・保存した担当者の基準は同じエンジンを使う。以前の承認の議論は経緯として残す。

## 目的

外出1回について、時刻表の上で成り立つかをコードで判定する。行き、目的地での時間、帰りまで（R3）。結果を理由と
一緒に1つ返す（R4）。

## 入力（R2）

上の英語版の JSON の形。
- `origin` と `stop` は時刻表にあるバス停の名前。1つの名前に乗り場が複数あることがある
- バス停は ID ではなく名前で指定する。画面では、自由に打たせずバス停の一覧から選ばせる。末尾の[経緯](#経緯)
  （11/13 16:51–16:58）を参照
- `destinations` はリスト。授業版では目的地は1件
- 外出は `outings/` に1件1ファイルの JSON で置く。ファイルには `about`（誰の外出か、値ごとの理由、手で確かめた結果）を
  足してよい。エンジンは使わない。テスト用の外出セット（R5）の始まり
- `max_transfers` は 0（直通の便だけ）か 1（同じ名前のバス停で1回乗り換え。D-42）。ほかの値は `unable_to_determine` にし、黙って無視しない
- `appointment`（なくてもよい。行き先に書く。"HH:MM"）：行きは「予約 − `walk_dest_min`」までにバス停に着く便に限り、用事は予約の時刻から
  始まる（D-41、D-42）。なければ着いたらすぐ始める。病院に限らず、講座・予約・待ち合わせなど始まりが決まったものに使える
- `budget_yen`（なくてもよい。円の整数）：外出全体を払ういちばん安い公表された方法（現金か、使うすべてのバスに使える1日券）と比べる（D-43）。
  なければ運賃は出すが、比べない
- 徒歩は2つの分数で、本人か外出のファイルが与える。計算はしない。省略するとそれぞれ0。授業版の画面では、それぞれ 0／5／10／15 から選ぶ
  - `walk_home_min`：家 ↔ 最初のバス停
  - `walk_dest_min`：着いたバス停 ↔ 目的地

  どちらも行きと帰りの両方に使う（同じ道を逆にたどるため）。古い `max_walk_min` と `walk_min` は使わない。0 以外が来たら
  `unable_to_determine` にし、黙って無視しない

## 出力（R4）

build-brief と同じ形。状態と理由は英語版の表のとおり。`max_transfers: 0` の結果の形は R3a の前と同じ。
- `max_transfers: 1` のときは、`outward` と `return` に `legs`（乗る便ごとの路線・便・乗る停留所と時刻・降りる停留所と時刻・乗り場の ID）、
  `transfers`（停留所、着、発、待ち時間、最低乗り換え時間、乗り場の間の距離。直通なら空）、`backup`（乗り継ぎを逃したときの次の便と、
  それでも間に合うか。直通かない場合は `null`）が付く。結果には `notes` があり、遅れのデータが公開されていないことを必ず書く。例は `outings/tc-001.json`
- 行きと帰りが見つかれば、`max_transfers` にかかわらず `fare` が付く（R3c、D-43）：`outward_yen`、`return_yen`、`total_yen`（大人・現金・
  1回ごと。運賃の公表がないバスがあれば `null` にし、`unknown_routes` に書く）、`basis`、`day_pass`（名前、値段、出典、安いか。使うバスすべてに
  使えるものがなければ `null`）、`notes`（子どもや障害者手帳の割引）
- 時刻表上は成立／その日はバスがない／行きの便がない／予約に間に合う便がない（`arrives_after_appointment`）／用事が終わる前に最終便が出る／
  帰りが期限に間に合わない／予算を超える（`over_budget`）／その日は帰る方向の便がない
- 判定できない：バス停の名前が時刻表にない／日付が時刻表の有効期間の外／必要な時刻がデータにない／乗り場の場所がデータになく、
  乗り場の間の徒歩が分からない（`missing_location`）／予算があるのに運賃の公表がないバスがある（`fare_unknown`）／この版ではできないことを入力が求めている（2回以上の乗り換え、`max_walk_min` や `walk_min`、負の徒歩）

## しくみ

1. データの層が、その日に走る便を、停まる順のバス停と乗り場の場所と一緒に読み込む（`src/lwd/data/timetable.py`）
2. 判定エンジン（`src/lwd/engine/journey.py`）はそれだけを使い、データベースには触らない
3. 経路：1つの便に乗る直通か、（`max_transfers: 1` なら）同じ名前のバス停でつないだ2つの便。着く時刻 ＋ 最低時間 ≦ 出る時刻 なら
   乗り継げる。最低時間 ＝ 2つの乗り場の間の徒歩（直線、分速80m、切り上げ）＋ 2分（D-38、D-39）。場所のない乗り場は 0m とせず、
   その乗り継ぎは外す。ほかに成り立つものがなければ `missing_location`。ループの路線では同じバス停を2回通ることがある
4. 選び方（D-40）：いちばん早く着く → いちばん遅く出る → 最後のバスに乗るのがいちばん遅い → バスの数が少ない。乗り継ぎを逃したときの
   次の便は、同じ最初の便と、あとの2本目の便でいちばんよいもの
5. 行き：`earliest_departure` ＋ `walk_home_min` 以降に出る。予約があれば「予約 − `walk_dest_min`」までに着く。`leave_home` は発時刻 − `walk_home_min`
6. 用事：着いた時刻 ＋ `walk_dest_min` か、それより遅ければ予約の時刻から始まり、`activity_min` 後に終わる
7. 帰り：用事の終わり ＋ `walk_dest_min` 以降に出る。`home` ＝ 着いた時刻 ＋ `walk_home_min` が期限まで
8. 運賃（D-43）：乗るたびにその路線の運賃を足す。データの層が `fare_attributes` と `fare_rules` から読む。単純な均一運賃（円、`transfers = 0`、
   乗る・降りる場所やゾーンの条件なし）のときだけで、それ以外は不明とし 0円にしない。1日券は `data/fare_passes.json`（出典つきで手で書いた）から、
   フィードの取得元 URL で合わせて読む。運賃で便の選び方は変えない
9. コマンド（`scripts/check_outing.py`）は、データの層（`src/lwd/data/outings.py`、`timetable.py` の `open_database` と
   `feed_ids`）を通して外出のファイルを読み、データベースを開き、エンジンを呼ぶ。データベースにある時刻表データが1つならそれを
   使い、複数あれば `--feed-id` で指定する

`max_transfers: 0` のときは、理由の文は今も「No direct bus…」とする。乗り換えが要る外出を「バスがない」と言わないため。

## 動かし方

英語版の「Run」のコマンド。結果の JSON、空行、読める数行（状態、理由、行き、用事、帰り、前提、データ）の順に出る。出力は英語。
結果が何でも終了コードは 0。コマンドが動けないとき（データベースがない、外出のファイルが読めない、時刻表データが決まらない）だけ 2

## テスト

- 小さな見本の時刻表：成立／期限に間に合わない／祝日／ないバス停／時刻の欠け／行きの便がない
- 本物のあんバスで手で確かめた2件（データを落としていなければ飛ばす）
  1. 11/17（火）：みのりが丘３番街 9:18 → ベイシアモール入口 9:47、用事60分、帰り 12:07 → 12:28
     （10:25 の便はベイシアに寄らない）。**時刻表上は成立**
  2. 11/14（土）：15:58 → 16:27、用事60分、土曜はそのあとベイシアに寄る便がない。
     **適した便なし（用事が終わる前に最終便が出る）**
- 徒歩（`tests/test_journey.py`）：家側の徒歩で出る時刻と帰る時刻がずれる。目的地側の徒歩では用事の時刻だけがずれる。バス停までの
  徒歩で便に乗り遅れる。家までの徒歩で期限に遅れる。バス停に戻る徒歩で最終便に乗り遅れる。乗り換え・`max_walk_min`・`walk_min`・
  負の徒歩は受け付けない。本物のデータで、両端5分の hc-001（11/18 に Taka と Alex が手で確かめた）：9:18 → 9:47、
  店 9:52〜10:52、12:07 → 12:28、家 12:33。**時刻表上は成立**
- コマンド（`tests/test_check_outing.py`）：成り立つ外出は終了コード 0。ないバス停は結果であってエラーではない。データベースが
  ないときはメッセージを出して 0 以外。`outings/` のファイルが手で確かめたテストと同じ。手で確かめた2件を本物のデータでコマンドから流す
- 乗り換えと予約（`tests/test_transfers.py`。作り物の1日をその場で組む）：2分ちょうどなら乗り継げ、1分足りなければ乗れない。約100m 離れた
  乗り場は4分要る。場所のない乗り場は「分からない」で 0m としない。着く時刻が同じなら遅く出る便。ループの便は2回目に通るときに乗る。直通も
  見つかる。乗り継ぎを逃したときの次の便と、それが間に合うか。遅れのデータがない旨。`max_transfers` 0 では乗り換えず、2 は断る。用事は
  予約の時刻から始まる。遅刻は `arrives_after_appointment`（バス停からの徒歩を含む）。`appointment` の形を確かめる。本物のデータで
  `outings/tc-001.json`（11/24 に Taka が手で確かめた）：11/25（水）遠丸団地 8:13 → 安中駅 8:18、LL 8:20 → 碓氷病院前 8:33（予備 MS 8:25 → 8:39）、
  予約 9:00〜10:30、MS 11:47 → 安中駅 12:05、KS 12:10 → 遠丸団地 12:13。KS 12:10 を逃すと 14:13 で 13:00 に間に合わない。**時刻表上は成立**
- 運賃（`tests/test_fares.py`）：直通の往復は2回分、乗り換えごとにもう1回分。運賃の公表がない（一覧にない）路線は不明で 0円にしない。経路が
  なければ運賃も出さない。1日券を出し、安いかどうかを書き、使うバスすべてに使えなければ出さない。予算がいちばん安い払い方ちょうどなら成立、
  1円足りなければ `over_budget`、1日券がなければ現金で比べる、運賃が不明なら `fare_unknown`。`budget_yen` の形を確かめる。データの層が路線ごとの
  運賃を読み、このフィードの1日券だけを読み、運賃の表がなければ不明とする。実データ：tc-001 は 600円 ＋ 600円 ＝ 1,200円、1日券500円（安い）。
  hc-001 は 300円 ＋ 300円 ＝ 600円

## この単位でやらないこと

家や目的地との間の、場所から計算する徒歩（ODPT 版）、2回以上の乗り換え、営業時間（用事の時間帯）、1日に複数の目的地、オンデマンド、画面。
子ども・障害者の運賃、1か月券などの定期的な乗り放題券、タクシー券（注記だけか、扱わない）。

## 経緯

新しい順。過去の項目は書き換えない。

### 2026-11-24 14:03 — tc-001 の運賃を確認、予算を1日券とも比べることを確認（D-43）

- **問い：** (1) tc-001 の運賃の答えは正しいか。(2) 予算を現金だけでなく1日券とも比べてよいか。
- **考えたこと：** (1) 市のページ（2441）：大人1回300円、1日券500円、乗り継ぎ割引なし。tc-001 は4本（KS 8:13、LL 8:20、MS 11:47、KS 12:10）に
  乗るので、現金1,200円、1日券500円。(2) 例：予算600円は現金（1,200円）なら超えるが、車内で買える1日券（500円）なら足りる。
- **決めたこと（Taka）：** (1) 正しい。`outings/tc-001.json` に記録した。(2) はい、今の作りのとおり。
- **本文の変更：** なし（本文はすでにこの形）。登録簿の D-43 に予算の決まりを書いた。

### 2026-11-24 13:53 — 運賃と予算を作った（R3c、D-43）

- **問い：** D-43 のとおりに R3c を作る。
- **考えたこと：** テストを先に書いた（`tests/test_fares.py`、21件。コードの前に走らせて失敗を確かめた）。作る途中で D-43 の範囲で1つ選んだ：
  予算は、いちばん安い公表された払い方（現金か、使うバスすべてに使える1日券）と比べる。住民は1日券を車内で買えるため。1日券がなければ現金。
  Taka に確かめてもらう。
- **決めたこと：** 作った。手元のデータベースは運賃を読む前に取り込んでいたので、実データのテストは最初は運賃を「不明」と出した（正しい動き）。
  同じフィードのファイルを取り込み直して（`fetch_gtfs.py --from-disk`、SHA256 は同じ）運賃の表を足した。テストは185件通過。tc-001 の運賃の答え
  （現金1,200円、1日券500円）は Claude Code が市のページから書いたもので、Taka の確認待ち。
- **本文の変更：** 入力（`budget_yen`）、出力（`fare`、`over_budget`、`fare_unknown`）、しくみ（8）、テスト、この単位でやらないこと。

### 2026-11-24 13:38 — R3a と予約の時刻を作った。同点のときの規則を1つ追加（D-40、D-42）

- **問い：** 実データで、遠丸団地の帰りの「乗り継ぎを逃したときの次の便」が KS 14:10 ではなく 13:58 乗車になった。13:35 発の KS は
  安中駅に2回止まる（13:58 と、板鼻を回ったあとの 14:10）。どちらも 14:13 に着き、病院を出る時刻も同じなので、D-40 では区別できない。
- **考えたこと：** データの並び順に任せる。または、最後のバスに乗るのがいちばん遅い便を選ぶ（D-40 の「途中の時間を短く」に沿う）。
  この規則は、手で確かめた答えが 14:10 だったことから見つかったので、テストを通すための修正として済ませず、Taka に明示的に決めてもらった。
- **決めたこと（担当者の Taka）：** いちばん早く着く → いちばん遅く出る、のあとに「最後のバスに乗るのがいちばん遅い便」を足す。その次はバスの数が少ないほう。
- **本文の変更：** 入力、出力、しくみ、テスト、「この単位でやらないこと」を乗り換えと予約の時刻に合わせて書き直した。テストは164件通過
  （`tests/test_transfers.py` に新しく19件）。`test_journey.py` の「乗り換えは未対応」を「2回以上の乗り換えは未対応」に変えた（D-42）。

### 2026-11-24 13:26 — R3a の計画を承認、遠丸団地の時刻を手で確認（D-42）

- **問い：** 乗り換えと予約の時刻の入力と出力。遠丸団地のケースの人による確認。
- **考えたこと：** 12:57 に出した計画（入力 `appointment`、`max_transfers` は 0 か 1。最低乗り換え時間は D-38 と D-39、選び方は D-40。
  乗り場の座標がなければ 0m とせず「分からない」。出力 `legs`、`transfers`、`backup`。先に作り物の時刻表でテストを書き、次に実データのケース）。
- **決めたこと（担当者の Taka）：** 計画どおり。名前は `appointment`、同じ名前の停留所ならどこでも乗り換えられる、理由コードは
  `arrives_after_appointment`。Taka は確認表のすべての時刻を市の時刻表 PDF（KS 21624、LL 21625、MS 21627・21628、いずれも
  「2026年6月1日現在」）で確かめた：行き KS 8:13 → 安中駅 8:18、LL 8:20 → 碓氷病院前 8:33（予備 MS 8:25 → 8:39）。予約 9:00〜10:30。
  帰り MS 11:47 → 12:05、KS 12:10 → 遠丸団地 12:13。KS 12:10 を逃すと次は 14:13 着で 13:00 に間に合わない。
  列と行の目印は Claude Code が付けたもので、人の確認の対象ではない（Taka）。
- **本文の変更：** まだない。R3a を作るときに本文を直す。

### 2026-11-24 12:51 — 乗り換えがあるときにどの便を選ぶか（D-40）

- **問い：** 遠丸団地の確認表では、帰りに「病院を出たあと最初の便」を挙げていた（MS 10:57 → 安中駅 11:15、KS 12:10 まで55分待ち）。
  Taka から、所要時間と乗り換え時間がいちばん短い便を選ぶべきではないかと指摘があった。
- **考えたこと：** 直通の便のエンジンはすでに、いちばん早く着く便、同じなら出るのがいちばん遅い便を選んでいる
  （`src/lwd/engine/journey.py` の `_earliest`）。この帰りはどの便でも遠丸団地に12:13に着き、出るのがいちばん遅いのは
  MS 碓氷病院前 11:47 → 安中駅 12:05、KS 12:10（待ち5分）。
- **決めたこと（担当者の Taka）：** 乗り換えがあるときも同じ規則：終点にいちばん早く着く便、同じなら出るのがいちばん遅い便。
  他の候補は、乗り継ぎを逃したときの次の便（D-38）にだけ使う。
- **本文の変更：** まだない。R3a を作るときに出力に入れる。

### 2026-11-24 11:55 — 乗り換えの徒歩の速さ：分速80m（D-39）

- **問い：** D-38 で乗り場の間の徒歩の速さは未決だった。何を出典に、いくつにするか。
- **考えたこと：** 不動産の表示に関する公正競争規約施行規則 第9条(9)：道路距離80mにつき1分、1分未満は切り上げ（条文を確認）。
  国土交通省の都市構造の評価の指標（徒歩圏800m、高齢者徒歩圏500m。速さはない）。歩行者信号の秒速1.0m（引用で見ただけで未確認）。
  Seino ほか, PLoS ONE 2014（65歳以上の日本人、ふだんの歩行 0.92〜1.39 m/s、80歳以上の平均 0.92〜1.16 m/s）。Bohannon 1997・2011。
  OpenTripPlanner（v2.4 の `walkSpeed` 1.33 m/s、`transferSlack` 2分）。Google の歩く速さは非公開。
- **決めたこと：** 初期値は分速80m。高齢者向けの選択肢として秒速1.0m。乗り場の間はデータの座標による直線距離で、回り道の係数はかけない
  （出典がない）ため、徒歩が短めに出ることがある。Taka は同意。Alex も同意（Taka が伝えた）ため D-39 は採用。遠丸団地のケースには影響しない
  （安中駅は1つの乗り場で0m）。
- **本文の変更：** まだない。R3a を作るときに入力と出力に入れる。

### 2026-11-20 18:04 — 乗り換えの最低時間を見直し：乗り場の間の徒歩＋2分（D-38）

- **問い：** 0分（17:55 に決定）は一般的か。経路検索ではどう決めているか。
- **考えたこと：** GTFS（`transfers.txt` は任意、`min_transfer_time` は秒）。Google はデータに時間がなければ乗り場の組ごとに見積もる
  （計算の中身は非公開）。OpenTripPlanner は `transferSlack` の既定が120秒。日本の乗換案内は利用者が乗り換えの速さを選ぶ（ジョルダンの
  「余裕を持つ」）。データ：同じ名前の乗り場の間は中央値13m、最大約110m。安中駅は1つの乗り場。あんバスの過去・リアルタイムの遅れの
  データは公開されていない。
- **決めたこと：** 最低乗り換え時間 ＝ 2つの乗り場の間の徒歩 ＋ 2分。着く時刻 ＋ 最低時間 ≦ 出る時刻 なら乗り継げる。結果に待ち時間、
  乗り遅れたときの次の便、遅れのデータがないことを示す。歩く速さとその出典は未決（Taka。Alex は記録なし）。17:55 の項目を置き換える。
  遠丸団地のケース：0m ＋ 2分なので、08:18 着 → 08:20 の LL に乗り継げる。予備は 08:25 の MS（08:39 着）。
- **本文の変更：** まだない。R3a を作るときに入力と出力に入れる。

### 2026-11-20 17:55 — 乗り換えの最低時間：0分、待ち時間を示す（D-38）

- **問い：** 乗り換えに最低何分みるか。固定の3分を出典なしで提案していた。
- **考えたこと：** データ：`transfers.txt` はあるが中身が空（見出しの行だけ）で、最低乗り換え時間は公開されていない。4路線とも安中駅の
  同じ乗り場（`8_01`）を使う。なぜ空かはわからない。市がほかの場所（時刻表の PDF など）で乗り換えの案内を出しているかは確かめていない。
- **決めたこと：** 0分。時刻表の上で着く時刻が出る時刻以前なら乗り継げるとみなす。結果に乗り換えごとの待ち時間を示す。遅れや離れた
  乗り場が問題になれば、出典をつけて見直す（Taka と Alex）。
- **本文の変更：** まだない。R3a を作るときに入力と出力に入れる。

### 2026-11-20 17:47 — 最初の乗り換えのケースを決めた（D-38）

- **問い：** 乗り換え（R3a）の最初の手で確かめるケースをどの外出にするか。
- **考えたこと：** 板鼻公民館 → 安中駅 → 松井田病院（公民館から 8:22 に出かける人は少ないので外した）。下磯部さざんかタウン →
  あんなかスマイルパーク → 田口医院（帰りを確かめていない）。遠丸団地 → 安中駅 → 碓氷病院。
- **決めたこと：** 平日、遠丸団地 → 碓氷病院前、9時から60分の通院（Taka）。行きも帰りも直通の便はない。Claude Code が GTFS から
  計算した候補の時刻で、**手での確認ではない**：KS 08:13 → 安中駅 08:18。LL 08:20 → 碓氷病院前 08:33（乗り換え2分）か MS 08:25
  → 08:39。帰りは RL 10:04 か MS 10:05 → 安中駅 10:23〜10:25。KS 10:48 → 遠丸団地 10:51。KS・LL・MS・RL の PDF で確かめる。
  「安中駅」の乗り場が路線ごとに同じかも見る。未決：乗り換えの最低時間（例：3分）。未見のケースではない。
- **本文の変更：** まだない（外出のファイルは手で確かめてから書く）。

### 2026-11-20 17:13 — 本文から状態の記述を移した（D-35）

- **問い：** 新しい決まりでは、今の状態は README.md にだけ書く。この本文の状態の記述をどうするか。
- **決めたこと：** README.md（「単位ごとの状態」）に移し、本文は設計だけにする。外した文は、ここにそのまま残す：

  > **状態（11/19）：** 直通の往復と用事を、家側・目的地側それぞれの入力された徒歩時間を含めて判定します。
  > 人が照合済みの元の2件に、[照合記録](midpoint-reference-checks.md)の出典照合済み・人の確認待ち3件を追加。
  > コマンド・確認済み住民入力・保存した担当者基準は同じエンジンを使用します。[画面の単位](midpoint-workspaces.md)に
  > 版1の検証・出典・権限・地図を記録。以前の承認議論は経緯として残し、本文は現在の中間を示します。
  > 乗り換え・予約時間帯・運賃は最終までの作業です。
- **本文の変更：** 状態の文を外すか、README.md とファイル自身の記録を指す文にした。

### 2026-11-18 22:06 — 承認点 2b（最初の理由だけを出す）を中間の動画でどう扱うか（ひとまず決定）

- **問い：** エンジンは行きから調べて最初の問題で止まるので、成り立たない外出には理由が複数あっても1つしか出ない（11/13 の承認点 2b）。
  動画で言うか
- **考えたこと：** A、Risks に1文で残す（正直。プランナーと R6 の理由の数え方にとって意味がある）。B、外して、30秒を大きいリスクに使う
- **決めたこと：** ひとまず A（Taka）。エンジンが理由をすべて出すようにするかは未決で、11/20 に決める
- **本文の変更：** ここではなし。`docs/midpoint-video.md` の Risks の行にこの1文を入れた。同じ行の「歩く時間はまだ入れていない」は
  外した（徒歩は今、与えた分数で入っている。計算はしない）

### 2026-11-18 21:10 — 徒歩を家側と目的地側に分けた（決定・完了）

- **問い：** 1つの `walk_min` を4つの徒歩すべてに使っていた。行きと帰りが同じなのは自然（同じ道を逆にたどる）だが、家側と目的地側が
  同じに縛られていた。家からバス停は10分でも、モールの入口はバス停の目の前、ということがある
- **考えたこと：** A、1つのまま（一番簡単。その場合を表せない）。B、`walk_home_min` と `walk_dest_min` の2つにし、それぞれ行きと帰りの
  両方に使う。行きと帰りで時間が違う場合（坂道など）は、ODPT 版の計算した徒歩に回した
- **決めたこと：** B（Taka、21:08）。W1 を push する前に変えた。17:51 の「徒歩は1つの項目」をこれで置き換える。古い `walk_min`
  （push していない）は `max_walk_min` と同じく受け付けない。住民のページは選択が2つ、それぞれ 0／5／10／15。手で確かめた結果
  （5分と5分）はそのまま使える。テスト51件通過。家側10分・モール側0分の Web のテストを含む（9:08 に出る、9:18 → 9:47、店 9:47〜10:47、
  12:07 → 12:28、家 12:38。手で確かめた時刻から出したもので、PDF とは別に照らしていない）
- **本文の変更：** 入力、出力（例）、理由、しくみ（3〜5）、テスト

### 2026-11-18 19:15 — 徒歩の時間を作った（完了）

- **やったこと：** 17:48 と 17:51 の決定のとおり。`walk_min`（与えた分数、両端）を `max_walk_min` の代わりにした。乗り換え、
  `max_walk_min`、負の徒歩は `unable_to_determine` / `unsupported_input`（穴 1b をふさいだ）。結果に `outward.leave_home` と
  `return.home` を足した。住民のページでは 0／5／10／15 から選ぶ。テスト48件通過。両端5分の hc-001 を、手で確かめた時刻と照らすテストも含む
- **本文の変更：** 入力、出力（例と新しい理由）、しくみ（3〜5）、テスト、この単位でやらないこと

### 2026-11-18 18:23 — 両端5分の徒歩を足した hc-001 を手で確かめた（完了）

- **やったこと：** Taka と Alex が、市の KS 線の時刻表 PDF で確かめた。9:18 → 9:47、店に 9:52〜10:52、バス停に 10:57、12:07 まで帰りの便
  なし、12:07 → 12:28、家に 12:33 で 13:00 より前。時刻表の上で成立。徒歩のテストの期待する答えとして `outings/hc-001.json` に記録
- **メモ：** 確かめる前に、例として同じ時刻を見せていた。PDF で、10:57 から 12:07 の間に便がないことも含めて確かめた
- **本文の変更：** なし（徒歩のテストは、徒歩のコードと一緒に作る）

### 2026-11-18 17:51 — 授業版の徒歩の入力（決定）

- **問い：** 徒歩の分数を足すと（17:48、案 A）、住民が入れるのは時刻2つと分数3〜4つになる。スマホで入れる高齢の住民には多すぎないか
- **決めたこと：** 徒歩は1つの項目にし、0／5／10／15分から選ばせる。両端（家 → 最初のバス停、着いたバス停 → 目的地）に同じ値を使う。
  授業版では「歩ける上限」の項目は置かない。上限は ODPT 版で、歩く時間の計算（B）と一緒に戻す。住民が入れるのは、出発できる時刻、帰りの
  期限、目的地での時間、徒歩の分数。テスト用の外出は、徒歩の分数をファイルに書く
- **入力の形の案（作るときに確認）：** 外出の `walk_min` を `max_walk_min` の代わりにする。黙って無視される項目をなくすため。いつ作るかは未決
- **本文の変更：** まだなし

### 2026-11-18 17:48 — 歩く時間：今は与えた分数、後で計算（決定）

- **問い：** 歩く時間が0分（11/13 の承認ポイント1）。外出がバス停から出てバス停に戻る形のままで、入れられるか
- **考えたこと：** A、両端（家 → 最初のバス停、着いたバス停 → 目的地）に与えた分数の徒歩を足し、時刻をずらす。地図のデータは要らず、
  前提として表示する。B、場所から歩く時間を計算する。家と目的地の場所と、歩行のデータが要る（ODPT の計画にほこナビがあるが、安中市を含むかは
  未確認。OpenStreetMap と経路探索の道具なら外部の材料になる）。乗り換えのときのバス停の間の歩きも扱える
- **決めたこと：** 授業版は A。B は後で ODPT 版で、歩行のデータが安中市を含むか確かめてから。A をいつ作るか、入力の項目は、まだ承認が要る
- **本文の変更：** まだなし

### 2026-11-18 16:57 — 手で確かめた2件の時刻の理由（決定）

- **問い：** なぜ 9:00／13:00 と 15:30／20:00 か（11/13 の承認ポイント3。16:55 から未決）
- **決めたこと：** 運転をやめた高齢の住民として。1件目：午前に買い物をして、昼までに帰る。2件目：午後に買い物をして、夜までに帰る。
  買い物が終わる前に帰りの最終便が出るので不成立。値はそのまま
- **本文の変更：** なし。外出のファイル2つの `about.why_values`

### 2026-11-18 16:55 — 手で確かめた2件は誰の外出か（決定。時刻は未決）

- **問い：** 手で確かめた2件は誰の外出か（11/13 の承認ポイント3）
- **決めたこと：** 運転をやめた高齢の住民の買い物。2件とも
- **未決：** なぜ 9:00／13:00（1件目）と 15:30／20:00（2件目）か
- **本文の変更：** なし。`outings/hc-001.json` と `hc-002.json` の `about.who`

### 2026-11-18 16:52 — コマンドでの判定を作った（完了）

- **やったこと：** 16:24 に決めたとおり、コマンド、外出のファイル、「No direct bus」の言い換え。テスト21件すべて通過。手で確かめた
  2件を本物のデータでコマンドから流し、一致した
- **本文の変更：** 状態、入力（外出のファイル）、出力（直通の便）、しくみ（6と言い換え）、動かし方（新規）、テスト

### 2026-11-18 16:24 — コマンドでの判定を承認（決定、11/18 の定例）

- **問い：** 11/17 の下書き（下）と、その3つの未決の点を承認するか
- **決めたこと：** 下書きのとおり。フォルダの名前は `outings/`。出力は英語だけ。乗り換えを作るまでは、行きと帰りの理由の文の
  「No bus goes…」を「No direct bus goes…」にする。コマンドは、データベースにある時刻表データが1つならそれを使い、
  複数あれば `--feed-id` で指定する
- **メモ：** 後で画面を日本語にする妨げにはならない。結果には `status`、`reason_code`、時刻、バス停の名前があるので、画面は
  理由ごとの日本語の文の型（コードに書く）に当てはめればよい。画面の言語はまだ未決（11/13 の承認ポイント）
- **本文の変更：** コードがテストを通ってから

### 2026-11-17 — 下書き：1件の外出をコマンドで判定する（未決、11/18 に承認）

11/18 の定例を承認から始められるよう、前日に下書きした。コードはまだ書いていない。

- **問い：** 今、エンジンを呼んでいるのはテストだけ。中間の実演で、本物のデータで1件を判定して結果を見せるにはどうするか
- **案：**
  - **入力：** 外出1件を JSON のファイルにする（上の R2 の形）。新しいフォルダ `outings/` に1件1ファイル（自作のデータなので
    リポジトリに入れてよい）。ファイルには、誰の外出か、値ごとの理由も書く。コードを読まずに値を確かめられる。
    テスト用の外出セット（R5）の始まりにもなる。最初は手で確かめた2件、`outings/hc-001.json` と `outings/hc-002.json`
  - **コマンド：** `uv run python scripts/check_outing.py outings/hc-001.json`（`--db` は省略でき、既定は `data/lwd.sqlite`）
  - **出力：** build-brief の形の結果の JSON と、その下に数行の平文（状態、理由、行きの便、用事、帰りの便、前提、データの版）。
    結果が `no_suitable_journey` や `unable_to_determine` でも終了コードは 0（結果であって、エラーではない）。
    0 以外になるのは、コマンドが動けないときだけ（データベースがない、ファイルが読めない）
  - **層：** 外出のファイルを読むのはデータの層（`src/lwd/data/outings.py`）。スクリプトはデータの層とエンジンをつなぐだけ。
    エンジンは変えない
- **テスト（先に書く）：**
  1. 小さな見本の時刻表で、成り立つ外出は `works_by_timetable` と出て、終了コード 0
  2. ないバス停の外出は `unable_to_determine` と出て、それでも終了コード 0
  3. データベースがないときは、分かるメッセージを出して、終了コードは 0 以外
  4. `outings/hc-001.json` を読むと、手で確かめたテストと同じ外出になる（ファイルとテストが食い違わないように）
- **このステップでやらないこと：** データの取得日の表示（R7、11/20 へ）、画面、2件より多い外出
- **11/18 に決めること：** フォルダの名前 `outings/`。平文の行を英語にするか日本語にするか。実演の前に、理由の文の
  「No bus goes…」を「No direct bus goes…」に変えるか（11/13 の承認ポイントから）

**決めたこと：** まだなし。**本文の変更：** まだなし。

### 2026-11-13 16:59 — 最初の版の承認ポイント（未決）

案を承認する前にコードを書いた（16:45 に指摘）。以下が承認するポイント（16:59 に会話で示したもの）。

1. **乗り換えなし・歩きなし。** 今の意味：出発地と目的地が同じ便に乗っていること。自宅も店もバス停のすぐそばに
   あること
   - **「便がない」は、実は「直通の便がない」かもしれない。** 路線の乗り換えが要る外出（例：安中駅で KS から MS へ）は
     `no_outward_trip` になり、理由に「〜へ行くバスがない」と出る。失敗を言いすぎている。乗り換えを作るまでは
     「直通の便がない」と書くべきか
   - **歩く時間が0分。** 本当は両端で数分歩くので、結果は甘めに出る。中間はこのままでよいか。簡単な固定の歩き時間
     （外出ごとに分数を入れる）を今入れるか
   - **見つけた穴：** 入力に `max_walk_min` と `max_transfers` があるが、0 以外の値が来てもエンジンは何も言わずに
     無視する。0 以外のときは `unable_to_determine` を返す（または入力を受け付けない）ようにするか
   - **乗り換えをいつ足すか：** 授業の最終までか、ODPT 版か
2. **結果の理由の分け方。** 状態は3つ、理由は9種類（出力を参照）
   - **名前を付けたい条件はこれでよいか。** P2 の考え方は「外出を止めている条件に名前を付ける」こと。理由は
     「最終便が早すぎる」（`return_after_last_departure`）、「期限が厳しい」（`return_after_deadline`）、
     「その日は運休」などに対応していて、シナリオ比較（R6）で数えるのはこれになる。「始発が遅すぎる」など、
     足りないものはないか
   - **最初の失敗しか出さない。** 先に行きを確かめるので、行きも帰りも駄目なときは、行きの理由しか見えない
   - **時刻の欠け。** 使える便が1つでもあれば、ほかの便に欠けがあっても答えを出す。使える便がなく、欠けのある便
     なら行けたかもしれないときだけ `unable_to_determine` にする。これでよいか
   - **日曜・祝日**は、データが「便なし」と言っているので `no_suitable_journey`（判定できない、ではない）。
     これでよいか
   - **どの便を選ぶか。** 行きは「出発できる時刻より後で、一番早く着く便」、帰りは「一番早く帰り着く便」。住民が
     実際に選ぶ便と合っているか
   - **言葉。** 理由の文は英語で、バス停の名前は日本語。画面はどちらの言葉にするか
3. **手で確かめた2件の、出発できる時刻と帰りの期限。** 手で確かめたのはバスの時刻。条件は AI が決めた：1件目は
   9:00 以降に出て 13:00 までに帰る。2件目は 15:30 以降に出て 20:00 までに帰る
   - **この値で答えが決まる。** 期限を 12:00 にすると、1件目は失敗（`return_after_deadline`）になる
   - **現実的か。** 例：高齢の住民が午前中に買い物をして、昼までに帰る。誰の外出なのかを2人で決めて、書いておく
     必要がある
   - **どこに書くか。** 今はテストのコードの中にしかない。テスト用の外出セット（R5）に、値ごとの理由と一緒に
     書いておけば、コードを読まずに確認できる
   - **日付。** 11/17（火）と 11/14（土）は今の時刻表の有効期間内（2027/3/31 まで）。市が時刻表を変えたら、
     正解を確かめ直す必要がある

**すぐ直したほうがよいもの**（承認後に直す）：0 以外の値を黙って無視する穴（間違った結果を「成立」と出すおそれが
ある）と、「直通の便がない」への言い換え（失敗を言いすぎている）。

**決めたこと：** まだなし。**本文の変更：** まだなし。

### 2026-11-13 16:51–16:58 — バス停を名前で指定するか ID で指定するか（決定）

- **問い：** バス停の名前は一意か
- **調べたこと：** 乗り場ごとには一意でない（乗り場167、名前89。多くは方向ごとに2つ）。ただし、あんバスでは同じ名前は
  同じ場所（同じ名前の乗り場は最大113m の範囲）
- **選択肢：** ID（`stop_id` の "_" の前の番号）に移るか、名前のままにするか
- **決定：** 安中市だけで作るので名前のまま。別の地域のデータや、名前がぶつかるデータを足すときに見直す。画面では
  自由に打たせず一覧から選ばせる（名前に全角の数字が入る。例：３）
- **本文の変更：** 入力（R2）のバス停の名前の項目
