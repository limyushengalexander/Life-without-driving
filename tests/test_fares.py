"""Tests for R3c: fares and a budget (D-43).

- The fare is the published adult cash fare per boarding (An-bus: ¥300, no transfer discount), from the feed's
  fare_attributes and fare_rules, read by the data layer.
- A route without a published fare makes the fare unknown (None), never ¥0.
- A one-day pass, from a small hand-entered data file sourced from the city's page, is shown when it covers every
  bus used; the result says whether it is cheaper than cash.
- budget_yen (optional): over the cheapest published way to pay -> no_suitable_journey / over_budget; unknown fare
  with a budget -> unable_to_determine / fare_unknown.
"""

import json
import sqlite3
import zipfile
from datetime import date
from pathlib import Path

import pytest

from lwd.data.gtfs_import import import_feed
from lwd.data.timetable import DayTimetable, StopTime, Trip, load_day
from lwd.engine.inputs import validate_outing
from lwd.engine.journey import check_outing

ROOT = Path(__file__).resolve().parent.parent
FIXTURE = Path(__file__).parent / "fixtures" / "mini_gtfs"
REAL_DB = ROOT / "data" / "lwd.sqlite"

NAMES = {"D": "Danchi", "E": "Eki", "B": "Byoin"}
POINTS = {"D": (36.29, 138.89), "E": (36.30, 138.90), "B": (36.31, 138.91)}
PASS = {"name": "One-day pass", "price_yen": 500, "route_ids": None, "source": "https://example.org/pass"}


def mins(hhmm):
    h, m = hhmm.split(":")
    return int(h) * 60 + int(m)


def trip(trip_id, route, *calls):
    return Trip(trip_id, route, tuple(StopTime(i + 1, s, NAMES[s], mins(t), mins(t)) for i, (s, t) in enumerate(calls)))


DIRECT = (trip("P", "R", ("D", "08:00"), ("B", "08:30")), trip("Q", "R", ("B", "11:00"), ("D", "11:30")))
VIA_EKI = (
    trip("A", "R", ("D", "08:00"), ("E", "08:10")), trip("B1", "S", ("E", "08:15"), ("B", "08:30")),
    trip("C", "S", ("B", "11:00"), ("E", "11:15")), trip("D1", "R", ("E", "11:20"), ("D", "11:30")),
)


def make_day(*trips, fares=None, passes=(PASS,)):
    return DayTimetable(
        day=date(2026, 11, 25), feed_id="f", data_version="test", in_valid_dates=True,
        stop_names={s.stop_name for t in trips for s in t.stops}, trips=list(trips), stop_points=dict(POINTS),
        route_fares={"R": 300, "S": 300} if fares is None else fares, day_passes=list(passes),
    )


def outing(**overrides):
    base = {
        "outing_id": "t", "date": "2026-11-25", "origin": "Danchi",
        "destinations": [{"stop": "Byoin", "activity_min": 60}],
        "earliest_departure": "07:30", "return_deadline": "13:00",
        "walk_home_min": 0, "walk_dest_min": 0, "max_transfers": 1,
    }
    base.update(overrides)
    return base


# --- Fare per boarding --------------------------------------------------------------


def test_direct_round_trip_is_two_fares():
    r = check_outing(outing(max_transfers=0), make_day(*DIRECT))
    f = r["fare"]
    assert (f["outward_yen"], f["return_yen"], f["total_yen"]) == (300, 300, 600)
    assert "adult" in f["basis"].lower() and "cash" in f["basis"].lower()


def test_each_transfer_is_another_fare():
    r = check_outing(outing(), make_day(*VIA_EKI))
    f = r["fare"]
    assert (f["outward_yen"], f["return_yen"], f["total_yen"]) == (600, 600, 1200)


def test_route_without_a_published_fare_is_unknown_not_zero():
    r = check_outing(outing(), make_day(*VIA_EKI, fares={"R": 300, "S": None}))
    f = r["fare"]
    assert f["total_yen"] is None and f["outward_yen"] is None and f["return_yen"] is None
    assert f["unknown_routes"] == ["S"]
    assert r["status"] == "works_by_timetable"  # an unknown fare does not change the timetable result


def test_route_missing_from_the_fare_list_is_unknown_too():
    r = check_outing(outing(), make_day(*VIA_EKI, fares={"R": 300}))
    assert r["fare"]["total_yen"] is None and r["fare"]["unknown_routes"] == ["S"]


def test_no_fare_when_there_is_no_journey():
    r = check_outing(outing(earliest_departure="09:00"), make_day(*VIA_EKI))
    assert r["status"] == "no_suitable_journey"
    assert r.get("fare") is None


def test_fare_notes_mention_other_fares():
    r = check_outing(outing(), make_day(*VIA_EKI))
    assert any("half" in n.lower() for n in r["fare"]["notes"])


# --- One-day pass -------------------------------------------------------------------


def test_day_pass_is_shown_when_cheaper():
    r = check_outing(outing(), make_day(*VIA_EKI))
    p = r["fare"]["day_pass"]
    assert (p["price_yen"], p["cheaper"], p["source"]) == (500, True, "https://example.org/pass")


def test_day_pass_not_cheaper_is_said_so():
    dear = dict(PASS, price_yen=700)
    r = check_outing(outing(max_transfers=0), make_day(*DIRECT, passes=(dear,)))
    assert r["fare"]["day_pass"]["cheaper"] is False


def test_day_pass_that_does_not_cover_every_bus_is_not_offered():
    only_r = dict(PASS, route_ids=["R"])
    r = check_outing(outing(), make_day(*VIA_EKI, passes=(only_r,)))
    assert r["fare"]["day_pass"] is None


def test_no_pass_file_means_no_pass():
    r = check_outing(outing(), make_day(*VIA_EKI, passes=()))
    assert r["fare"]["day_pass"] is None


# --- Budget ---------------------------------------------------------------------------


def test_budget_at_the_cheapest_way_to_pay_works():
    r = check_outing(outing(budget_yen=500), make_day(*VIA_EKI))
    assert (r["status"], r["reason_code"]) == ("works_by_timetable", "ok")


def test_over_budget():
    r = check_outing(outing(budget_yen=499), make_day(*VIA_EKI))
    assert (r["status"], r["reason_code"]) == ("no_suitable_journey", "over_budget")
    assert r["fare"]["total_yen"] == 1200  # the fare is still shown


def test_budget_counts_cash_when_there_is_no_pass():
    r = check_outing(outing(budget_yen=600), make_day(*VIA_EKI, passes=()))
    assert r["reason_code"] == "over_budget"
    r = check_outing(outing(budget_yen=1200), make_day(*VIA_EKI, passes=()))
    assert r["reason_code"] == "ok"


def test_budget_with_unknown_fare_is_unable_to_determine():
    r = check_outing(outing(budget_yen=2000), make_day(*VIA_EKI, fares={"R": 300, "S": None}))
    assert (r["status"], r["reason_code"]) == ("unable_to_determine", "fare_unknown")


def test_budget_is_validated():
    assert validate_outing(outing(budget_yen="800"))["budget_yen"] == 800
    with pytest.raises(ValueError, match="budget_yen"):
        validate_outing(outing(budget_yen=-1))


# --- Data layer: fares from the feed, passes from the data file ------------------------


@pytest.fixture
def fare_db(tmp_path):
    zip_path = tmp_path / "feed.zip"
    with zipfile.ZipFile(zip_path, "w") as z:
        for f in FIXTURE.iterdir():
            z.write(f, f.name)
        z.writestr("fare_attributes.txt", "fare_id,price,currency_type,payment_method,transfers\nF1,300,JPY,0,0\n")
        z.writestr("fare_rules.txt", "fare_id,route_id,origin_id,destination_id\nF1,R1,,\n")  # R2 has no fare
    db_path = tmp_path / "test.sqlite"
    feed_id = import_feed(zip_path, db_path, source_url="https://example.org/feed.zip", licence="test",
                          retrieved_at="2026-11-13T00:00:00Z")
    conn = sqlite3.connect(db_path)
    yield conn, feed_id, tmp_path
    conn.close()


def test_data_layer_reads_fares_per_route(fare_db):
    conn, feed_id, _ = fare_db
    day = load_day(conn, feed_id, date(2026, 11, 20))
    assert day.route_fares == {"R1": 300, "R2": None}


def test_data_layer_reads_passes_for_this_feed_only(fare_db):
    conn, feed_id, tmp = fare_db
    passes = tmp / "passes.json"
    passes.write_text(json.dumps({"passes": [
        {"feed_source_url": "https://example.org/feed.zip", "name": "One-day pass", "price_yen": 500,
         "route_ids": None, "source": "https://example.org/pass", "checked": "2026-11-24"},
        {"feed_source_url": "https://other.example/feed.zip", "name": "Other", "price_yen": 1,
         "route_ids": None, "source": "https://other.example", "checked": "2026-11-24"},
    ]}), encoding="utf-8")
    day = load_day(conn, feed_id, date(2026, 11, 20), passes_file=passes)
    assert [(p["name"], p["price_yen"]) for p in day.day_passes] == [("One-day pass", 500)]


def test_data_layer_without_fare_tables_gives_unknown_fares(tmp_path):
    zip_path = tmp_path / "feed.zip"
    with zipfile.ZipFile(zip_path, "w") as z:
        for f in FIXTURE.iterdir():
            z.write(f, f.name)
    db_path = tmp_path / "t.sqlite"
    feed_id = import_feed(zip_path, db_path, source_url="https://example.org/", licence="t", retrieved_at="x")
    with sqlite3.connect(db_path) as conn:
        day = load_day(conn, feed_id, date(2026, 11, 20))
    assert day.route_fares == {}


def test_the_annaka_pass_file_cites_its_source():
    data = json.loads((ROOT / "data" / "fare_passes.json").read_text(encoding="utf-8"))
    one_day = [p for p in data["passes"] if p["price_yen"] == 500]
    assert one_day and one_day[0]["source"].startswith("https://www.city.annaka.lg.jp/") and one_day[0]["checked"]


# --- Real data ----------------------------------------------------------------------------

needs_real_data = pytest.mark.skipif(not REAL_DB.exists(), reason="run scripts/fetch_gtfs.py first")


def real_result(case):
    conn = sqlite3.connect(REAL_DB)
    try:
        feed_id = conn.execute("SELECT feed_id FROM feeds ORDER BY imported_at DESC LIMIT 1").fetchone()[0]
        day = load_day(conn, feed_id, date.fromisoformat(case["date"]))
    finally:
        conn.close()
    return check_outing(validate_outing(case), day)


@needs_real_data
def test_tomaru_danchi_fare_from_the_city_page():
    case = json.loads((ROOT / "outings" / "tc-001.json").read_text(encoding="utf-8"))
    want = case["expected"]["fare"]
    f = real_result(case)["fare"]
    assert (f["outward_yen"], f["return_yen"], f["total_yen"]) == (want["outward_yen"], want["return_yen"], want["total_yen"])
    assert (f["day_pass"]["price_yen"], f["day_pass"]["cheaper"]) == (want["day_pass_yen"], True)


@needs_real_data
def test_hc_001_direct_round_trip_fare():
    # Two boardings at the city's adult fare of ¥300 (https://www.city.annaka.lg.jp/page/2441.html, read Nov 24).
    case = json.loads((ROOT / "outings" / "hc-001.json").read_text(encoding="utf-8"))
    f = real_result(case)["fare"]
    assert (f["outward_yen"], f["return_yen"], f["total_yen"]) == (300, 300, 600)
