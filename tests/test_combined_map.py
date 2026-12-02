"""A single street-map surface receives only faithful public route and stop data."""

from copy import deepcopy
from html.parser import HTMLParser
import json

from lwd.web import map_view
from test_map import svg_of


class Elements(HTMLParser):
    def __init__(self, markup):
        super().__init__()
        self.nodes = []
        self.feed(markup)

    def handle_starttag(self, tag, attrs):
        self.nodes.append((tag, dict(attrs)))

    def matching(self, tag=None, css_class=None):
        return [attrs for name, attrs in self.nodes
                if (tag is None or name == tag)
                and (css_class is None or css_class in attrs.get("class", "").split())]


def inspect(markup):
    elements = Elements(markup)
    surface, = elements.matching(css_class="interactive-map")
    return elements, surface, json.loads(surface["data-public-map"])


def test_combined_map_has_one_deferred_surface_and_visible_neutral_fallback():
    locations = {"Station": [36.3, 138.9], "Hospital": [36.31, 138.91]}
    geometries = [{"route_id": "R", "trip_id": "private-trip-id", "outing_id": "private-outing-id",
                   "status": "works_by_timetable", "geometry_kind": "gtfs_shape",
                   "coordinates": [[36.3, 138.9], [36.305, 138.902], [36.31, 138.91]]}]
    markup = map_view.render_combined_map(locations, geometries)
    elements, surface, data = inspect(markup)
    assert "hidden" in surface
    fallback, = elements.matching(css_class="map-fallback")
    assert "hidden" not in fallback
    assert not elements.matching("iframe")
    assert {node["src"] for node in elements.matching("script")} == {"/assets/leaflet.js", "/assets/map.js"}
    assert all("defer" in node for node in elements.matching("script"))
    assert any(node.get("href") == "/assets/leaflet.css" for node in elements.matching("link"))
    assert elements.matching(css_class="map-status")[0]["aria-live"] == "polite"
    assert "hidden" in elements.matching(css_class="map-reset")[0]
    assert set(data) == {"paths", "stops", "missing"}
    assert set(data["paths"][0]) == {"route_id", "color", "geometry_kind", "coordinates"}
    assert data["paths"][0]["coordinates"] == geometries[0]["coordinates"]
    assert all(set(stop) == {"name", "label", "lat", "lon"} for stop in data["stops"])
    assert "private-trip-id" not in markup and "private-outing-id" not in markup
    assert "Outcome legend" not in markup and "data-status=" not in markup
    assert any(node.tag == "polyline" for node in svg_of(markup).iter())
    assert "OpenStreetMap contributors" in markup
    assert any(node.get("href") == "https://www.openstreetmap.org/copyright" for node in elements.matching("a"))
    assert "not a selected journey or live service" in markup


def test_combined_map_json_roundtrips_hostile_labels_without_active_markup():
    stop = '<script>alert("stop")</script> & \'quoted\''
    route = '\"><img src=x onerror="alert(1)">'
    markup = map_view.render_combined_map({stop: [36.3, 138.9]}, [
        {"route_id": route, "geometry_kind": "gtfs_shape", "coordinates": [[36.3, 138.9], [36.31, 138.91]]}])
    elements, _, data = inspect(markup)
    assert data["stops"][0]["name"] == stop and data["stops"][0]["label"] == stop
    assert data["paths"][0]["route_id"] == route
    assert len(elements.matching("script")) == 2
    assert not elements.matching("img")
    assert all(not any(key.startswith("on") for key in attrs) for _, attrs in elements.nodes)
    assert stop not in markup and route not in markup


def test_combined_map_splits_missing_and_unsupported_coordinates_without_moving_points():
    good = [[36.3, 138.9], [36.31, 138.91], [36.32, 138.92], [36.33, 138.93]]
    locations = {"Origin": good[0], "Missing": None, "Infinite": [float("inf"), 139],
                 "NaN": [36, float("nan")], "Polar": [89, 139], "Longitude": [36, 181],
                 "病院": good[-1]}
    geometries = [{"route_id": "R", "geometry_kind": "straight_stop_connections",
                   "coordinates": [*good[:2], [89, 139], good[2], None, *good[2:]]}]
    _, _, data = inspect(map_view.render_combined_map(locations, geometries, {"病院": "びょういん"}))
    assert [path["coordinates"] for path in data["paths"]] == [good[:2], good[2:]]
    assert set(data["missing"]) == {"Missing", "Infinite", "NaN", "Polar", "Longitude"}
    assert len(data["stops"]) == 2
    assert next(stop for stop in data["stops"] if stop["name"] == "病院")["label"] == "Byōin (病院)"


def test_combined_map_deduplicates_by_route_and_kind_with_stable_colors_and_order():
    points = [[36.3, 138.9], [36.31, 138.91]]
    geometries = [{"route_id": route, "geometry_kind": kind, "coordinates": points}
                  for route, kind in (("B", "gtfs_shape"), ("A", "straight_stop_connections"),
                                      ("B", "gtfs_shape"), ("A", "gtfs_shape"))]
    locations = {"B": points[1], "A": points[0]}
    original = deepcopy((locations, geometries))
    markup = map_view.render_combined_map(locations, geometries)
    _, _, data = inspect(markup)
    assert len(data["paths"]) == 3
    assert len({path["color"] for path in data["paths"] if path["route_id"] == "A"}) == 1
    assert all(path["color"] in map_view._ROUTES for path in data["paths"])
    assert (locations, geometries) == original
    assert markup == map_view.render_combined_map(dict(reversed(list(locations.items()))), list(reversed(geometries)))
    colors = {node.attrib["data-route"]: node.attrib["stroke"] for node in svg_of(markup).iter() if node.tag == "polyline"}
    assert all(colors[path["route_id"]] == path["color"] for path in data["paths"])


def test_combined_map_without_coordinates_keeps_missing_names_and_no_default_place():
    markup = map_view.render_combined_map({"Unknown stop": None, "Polar stop": [90, 0]}, [])
    _, _, data = inspect(markup)
    assert data == {"paths": [], "stops": [], "missing": ["Polar stop", "Unknown stop"]}
    assert "No mapped coordinates are available" in markup
    assert "Unknown stop" in markup and "Polar stop" in markup
    assert "bbox=" not in markup and not Elements(markup).matching("iframe")
