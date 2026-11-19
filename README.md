# Life Without Driving

A web app that checks whether someone without a car can complete an outing and get back the same day. It covers the
outward journey, the time at the destination and the return journey, using published timetables.

The first study area is Annaka, Japan. The project starts as a class project and will later be extended for the
ODPT Open Data Challenge.

## Status

R1 (timetable import) works. R3 first version: checks one outing with direct buses and given walking minutes, from the command
line (`scripts/check_outing.py`, outings in `outings/`) and from a minimal local web page (`scripts/serve.py`): a
resident form and a planner table. No login, roles or map yet.

## Run

Needs [uv](https://docs.astral.sh/uv/).

```
uv sync
uv run pytest                          # tests
uv run python scripts/fetch_gtfs.py    # download the An-bus timetable and import it into data/lwd.sqlite
uv run python scripts/fetch_gtfs.py --from-disk   # re-import the downloaded file (keeps its retrieval date)
uv run python scripts/check_outing.py outings/hc-001.json   # check one outing by the published timetable
uv run python scripts/serve.py                            # local web page: http://localhost:8000/resident and /planner
# add --romaji to either command to show romanized stop readings (for the English-speaking class demo)
```

## Documents

- [Build brief](docs/build-brief.md): what we build — requirements, scope, the shape of a result, data, units
- [Plan](docs/plan.md): when and who — meetings, requirements per meeting, homework and hours
- [Prompt log](docs/prompt-log.md): every prompt given to an AI tool, in Japanese and English
- [CLAUDE.md](CLAUDE.md): instructions for AI coding tools

## Data

- Annaka City route bus (An-bus) GTFS, from the GTFS Data Repository (gtfs-data.jp), published by Annaka City under
  CC BY 4.0.
