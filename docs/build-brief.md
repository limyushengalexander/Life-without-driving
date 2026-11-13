# Build Brief (draft)

This is a starting point. It covers the class version first. Please change anything that doesn't fit.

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

## 4. First units

| Unit | Done when |
|---|---|
| Repository, README, project instructions for the AI tools | Everyone can run it locally |
| Fixed-route data import | Timetables load, and missing values stay missing rather than becoming 0 |
| Journey engine | Results match the five outings checked by hand |
| Result card | It displays the sample results above |
| Test outing set | It covers works, fails and unable to determine, with some cases kept unseen |

Each unit follows the same steps: write down the expected input and output, write the test, approve the AI's plan,
check the result, have one other person review it, and show it at the next meeting.

## 5. Questions to decide together

1. **Login:** the term project doesn't require it. Do we still need it for the class version, or could we skip it
   and keep the class and ODPT versions closer?
2. **Screens:** two workspaces, or one simpler screen for now? Either way, we should keep the comparison of
   journeys helped and harmed.
3. **Test cases:** start with five and grow toward 20–30?
4. **AI explanation (R8):** build it after the core works, or leave it as a stretch goal?
