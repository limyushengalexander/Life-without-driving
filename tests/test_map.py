"""The offline map plots published coordinates and truthful baseline outcomes."""

import re
from xml.etree import ElementTree as ET

from lwd.web.map_view import render_map


def case(name, origin, status="works_by_timetable", destination="Hospital"):
    return {"outing": {"outing_id": name, "origin": origin,
                       "destinations": [{"stop": destination, "activity_min": 60}]},
            "result": {"status": status}}


def svg_of(markup):
    return ET.fromstring(re.search(r"<svg\b.*?</svg>", markup, flags=re.S).group(0))


def origins(markup):
    return {node.attrib["data-origin"]: node for node in svg_of(markup).iter()
            if "data-origin" in node.attrib}


def test_projection_preserves_north_and_east_and_links_the_calculated_cases():
    rows = [case("south", "South"), case("north", "North"), case("east", "East")]
    locations = {"South": {"lat": 36.3, "lon": 138.9}, "North": {"lat": 36.31, "lon": 138.9},
                 "East": {"lat": 36.3, "lon": 138.91}, "Hospital": {"lat": 36.305, "lon": 138.905}}
    markup = render_map(rows, locations, [])
    markers = origins(markup)
    assert float(markers["North"].attrib["data-y"]) < float(markers["South"].attrib["data-y"])
    assert float(markers["East"].attrib["data-x"]) > float(markers["South"].attrib["data-x"])
    assert markers["South"].attrib["data-lat"] == "36.3"
    assert markers["South"].attrib["data-lon"] == "138.9"
    svg = svg_of(markup)
    assert svg.attrib["viewBox"] == "0 0 900 480"
    links = {node.attrib.get("href") for node in svg.iter() if node.tag == "a"}
    assert {"#case-south", "#case-north", "#case-east"} <= links
    assert "Japan local" not in markup  # a map must not imply a service-day calculation
    assert "North" in markup and "Latitude" in markup and "Longitude" in markup


def test_same_origin_uses_mixed_marker_but_retains_every_case_link():
    rows = [case("works", "Station"), case("fails", "Station", "no_suitable_journey"),
            case("unknown", "Other", "unable_to_determine")]
    locations = {"Station": {"lat": 36.3, "lon": 138.9}, "Other": {"lat": 36.31, "lon": 138.91}}
    markup = render_map(rows, locations, [])
    assert origins(markup)["Station"].attrib["data-status"] == "mixed"
    assert origins(markup)["Other"].attrib["data-status"] == "unable_to_determine"
    for name in ("works", "fails", "unknown"):
        assert f'href="#case-{name}"' in markup
    for label in ("Works by the published timetable", "No suitable journey", "Unable to determine", "Mixed outcomes"):
        assert label in markup


def test_missing_coordinates_are_omitted_and_explained_not_replaced_by_zero():
    rows = [case("known", "Station"), case("missing", "Unmapped")]
    locations = {"Station": {"lat": 36.3, "lon": 138.9}, "Unmapped": None, "Hospital": None}
    markup = render_map(rows, locations, [])
    assert set(origins(markup)) == {"Station"}
    assert "Unmapped" in markup and "coordinates unavailable" in markup
    assert 'data-lat="0"' not in markup
    assert "not town-wide coverage" in markup
    assert "not private resident itineraries" in markup


def test_published_route_shapes_and_schematic_fallback_are_distinguished_and_gaps_break_lines():
    rows = [case("one", "Station")]
    locations = {"Station": {"lat": 36.3, "lon": 138.9}, "Hospital": {"lat": 36.31, "lon": 138.91}}
    geometry = [
        {"route_id": "R1", "trip_id": "T1", "geometry_kind": "gtfs_shape",
         "coordinates": [[36.3, 138.9], [36.305, 138.902], [36.31, 138.91]]},
        {"route_id": "R2", "trip_id": "T2", "geometry_kind": "straight_stop_connections",
         "coordinates": [[36.3, 138.9], [36.301, 138.901], None, [36.31, 138.91]]},
    ]
    markup = render_map(rows, locations, geometry)
    polylines = [node for node in svg_of(markup).iter() if node.tag == "polyline"]
    route_lines = [node for node in polylines if node.attrib.get("data-route")]
    assert len(route_lines) == 2
    assert len(next(line for line in route_lines if line.attrib["data-route"] == "R2").attrib["points"].split()) == 2
    assert "Published GTFS route shapes" in markup
    assert "Straight stop connections" in markup
    assert "not road geometry" in markup


def test_map_escapes_untrusted_labels_and_can_romanize_stop_names():
    origin = '<script>alert("x")</script>'
    rows = [case("case\" onclick=\"bad", origin, destination="病院")]
    locations = {origin: {"lat": 36.3, "lon": 138.9}, "病院": {"lat": 36.31, "lon": 138.91}}
    markup = render_map(rows, locations, [], readings={"病院": "びょういん"})
    assert "<script>" not in markup
    assert "Byōin (病院)" in markup
    assert 'onclick="bad' not in markup
    svg_of(markup)  # escaped text and attributes remain valid XML


def test_no_usable_coordinates_and_empty_filter_result_have_clear_empty_states():
    markup = render_map([case("missing", "Unknown")], {"Unknown": None}, [])
    assert "No mapped coordinates are available" in markup
    assert "Unknown" in markup
    assert "No outings match" in render_map([], {}, [])
