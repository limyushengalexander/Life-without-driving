"""A route-and-stop overview must not imply outcomes at every starting stop."""

from html.parser import HTMLParser
from urllib.parse import parse_qs, urlsplit

import pytest

from lwd.web import map_view
from lwd.web.map_view import render_map
from test_map import case, svg_of


LOCATIONS = {
    "Station": {"lat": 36.3, "lon": 138.9},
    "Hospital": {"lat": 36.31, "lon": 138.91},
    "Other stop": {"lat": 36.305, "lon": 138.902},
}
GEOMETRY = [
    {"route_id": "R1", "geometry_kind": "gtfs_shape",
     "coordinates": [[36.3, 138.9], [36.305, 138.902], [36.31, 138.91]]},
    {"route_id": "R2", "geometry_kind": "straight_stop_connections",
     "coordinates": [[36.3, 138.9], [36.305, 138.902], None, [36.31, 138.91]]},
]


def test_clean_map_keeps_routes_and_all_published_stops_without_outcome_marks():
    rows = [case("one", "Station"), case("two", "Station", "no_suitable_journey")]
    markup = render_map(rows, LOCATIONS, GEOMETRY, show_outings=False)
    nodes = list(svg_of(markup).iter())
    assert not any("data-origin" in node.attrib or "data-status" in node.attrib
                   or "data-destination" in node.attrib for node in nodes)
    assert not any(node.tag == "a" for node in nodes)
    assert "Outcome legend" not in markup
    assert "Selected destination stop" not in markup
    assert "Mixed outcomes" not in markup
    assert "#case-one" not in markup
    assert {node.attrib["data-stop"] for node in nodes if "data-stop" in node.attrib} == set(LOCATIONS)
    routes = {node.attrib["data-route"]: node for node in nodes if node.tag == "polyline"}
    assert set(routes) == {"R1", "R2"}
    assert len(routes["R1"].attrib["points"].split()) == 3
    assert len(routes["R2"].attrib["points"].split()) == 2  # no line across missing coordinates
    assert "stroke-dasharray" not in routes["R1"].attrib
    assert "stroke-dasharray" in routes["R2"].attrib
    assert 'aria-label="Route legend"' in markup
    assert "Route R1" in markup and "Route R2" in markup
    assert "not a selected journey or live service" in markup


def test_clean_map_remains_context_when_outing_filters_change_or_match_nothing():
    full = render_map([case("one", "Station")], LOCATIONS, GEOMETRY, show_outings=False)
    filtered = render_map([], LOCATIONS, GEOMETRY, show_outings=False)
    assert filtered == full
    assert "No outings match" not in filtered
    assert "Routes and stops" in filtered


def test_neutral_stop_names_are_keyboard_accessible_and_escaped():
    unsafe = '<script>alert("stop")</script>'
    locations = {unsafe: [36.3, 138.9], "病院": [36.31, 138.91], "Missing": None}
    markup = render_map([], locations, [], readings={"病院": "びょういん"}, show_outings=False)
    nodes = list(svg_of(markup).iter())
    stops = [node for node in nodes if "data-stop" in node.attrib]
    assert len(stops) == 2
    assert all(node.attrib.get("tabindex") == "0" and node.attrib.get("aria-label") for node in stops)
    assert all(node.find("title") is not None and node.find("text") is not None for node in stops)
    assert "<script>" not in markup
    assert "Byōin (病院)" in markup
    assert "Missing" in markup and "coordinates unavailable" in markup
    assert "Hover or focus a stop" in markup
    assert 'data-lat="0"' not in markup


def test_clean_map_can_show_published_geometry_without_stop_locations():
    markup = render_map([], {}, GEOMETRY, show_outings=False)
    assert any(node.tag == "polyline" for node in svg_of(markup).iter())
    assert "No published stop locations are available" in markup
    assert "Published GTFS route shapes" in markup
    empty = render_map([], {"Missing": None}, [], show_outings=False)
    assert "No mapped coordinates are available" in empty
    assert "Outcome legend" not in empty


def test_default_still_shows_legacy_outing_markers():
    markup = render_map([case("one", "Station")], LOCATIONS, GEOMETRY)
    assert any(node.attrib.get("data-status") == "works_by_timetable" for node in svg_of(markup).iter())
    assert 'aria-label="Outcome legend"' in markup
    assert 'href="#case-one"' in markup


class _Elements(HTMLParser):
    def __init__(self, markup):
        super().__init__()
        self.elements = []
        self.feed(markup)

    def handle_starttag(self, tag, attrs):
        self.elements.append((tag, dict(attrs)))

    def all(self, name):
        return [attrs for tag, attrs in self.elements if tag == name]


def test_street_map_bounds_cover_published_stops_with_padding_in_osm_order():
    markup = map_view.render_street_map(LOCATIONS)
    frame, = _Elements(markup).all("iframe")
    url = urlsplit(frame["src"])
    assert (url.scheme, url.netloc, url.path) == (
        "https", "www.openstreetmap.org", "/export/embed.html")
    query = parse_qs(url.query)
    assert set(query) == {"bbox", "layer"}  # no resident input or selected-journey marker
    assert query["layer"] == ["mapnik"]
    assert list(map(float, query["bbox"][0].split(","))) == pytest.approx(
        [138.895, 36.295, 138.915, 36.315])  # west, south, east, north
    assert "&amp;layer=" in markup


def test_street_map_is_accessible_attributed_and_has_an_offline_alternative():
    markup = map_view.render_street_map(LOCATIONS)
    elements = _Elements(markup)
    frame, = elements.all("iframe")
    assert frame["title"] == "OpenStreetMap street map around published stops"
    assert frame["loading"] == "lazy"
    assert frame["referrerpolicy"] == "no-referrer"
    links = elements.all("a")
    assert all(link["target"] == "_blank" and set(link["rel"].split()) >= {"noopener", "noreferrer"}
               for link in links)
    assert any(link["href"] == "https://www.openstreetmap.org/copyright" for link in links)
    assert any("#map=" in link["href"] for link in links)
    assert "OpenStreetMap contributors" in markup
    assert "not a calculated journey or walking route" in markup
    assert "internet connection" in markup and "available offline" in markup
    assert not elements.all("script")  # provider code stays inside its own frame


def test_street_map_rejects_bad_coordinates_and_never_interpolates_stop_names():
    locations = {**LOCATIONS, '<script>alert("stop")</script>': None,
                 "Bad attribute": {"lat": '36\" onload=\"alert(1)', "lon": 139},
                 "Infinite": [float("inf"), 139], "Not a number": [36, float("nan")],
                 "Off earth": [36, 181], "Outside web map": [89, 139]}
    markup = map_view.render_street_map(locations)
    assert markup == map_view.render_street_map(LOCATIONS)
    assert "<script>" not in markup and "onload=" not in markup


def test_street_map_single_stop_bounds_are_finite_nonzero_and_within_web_map_limits():
    for point in ([0, 0], [85.05, 180], [-85.05, -180]):
        frame, = _Elements(map_view.render_street_map({"Stop": point})).all("iframe")
        west, south, east, north = map(float, parse_qs(urlsplit(frame["src"]).query)["bbox"][0].split(","))
        assert -180 <= west < east <= 180
        assert -85.051129 <= south < north <= 85.051129
        assert west <= point[1] <= east and south <= point[0] <= north


def test_street_map_with_no_usable_stop_locations_does_not_show_a_default_place():
    for locations in ({}, {"Missing": None}, {"Polar": [90, 0], "Broken": [float("nan"), 0]}):
        markup = map_view.render_street_map(locations)
        assert "no valid published stop coordinates" in markup
        assert not _Elements(markup).all("iframe")
        assert "bbox=" not in markup


def test_street_map_dom_size_does_not_grow_with_number_of_stops():
    small = _Elements(map_view.render_street_map(LOCATIONS))
    many = _Elements(map_view.render_street_map({str(i): [36.3 + i / 100000, 138.9] for i in range(10000)}))
    assert len(many.elements) == len(small.elements)
    assert len(many.all("iframe")) == 1
    assert len(many.all("iframe")[0]["src"]) < 200
