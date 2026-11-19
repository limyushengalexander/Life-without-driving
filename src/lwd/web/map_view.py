"""An offline geographic view of modelled baseline outings; pure presentation, no I/O.

Published stop coordinates and GTFS shapes supply geography. The latitude-adjusted
equirectangular projection is for a local study area, not global navigation. Missing
locations are omitted and named. Route lines show feed coverage, not the particular
vehicle a resident would take. There are no tile requests or external scripts.
"""

from __future__ import annotations

import html
import math

from lwd.text.romaji import label

_STATUSES = {
    "works_by_timetable": ("#157263", "W", "Works by the published timetable"),
    "no_suitable_journey": ("#b34933", "N", "No suitable journey"),
    "unable_to_determine": ("#586775", "?", "Unable to determine"),
    "mixed": ("#745299", "M", "Mixed outcomes"),
}
_ROUTES = ("#c18a32", "#3b8298", "#79854c", "#946b8d", "#717f9f")
_CSS = """<style>
.baseline-map{margin:24px 0;border:1px solid #dce1dc;border-radius:18px;overflow:hidden;background:#fbfcf8}
.baseline-map .map-heading{padding:22px 24px 10px}.baseline-map h2{margin:0 0 7px;font-size:1.32rem;color:#193d36}
.baseline-map p{margin:6px 0;color:#4c615b}.baseline-map svg{display:block;width:100%;height:auto;background:#f3f5ee}
.baseline-map .map-legend{display:flex;gap:10px 20px;flex-wrap:wrap;padding:12px 24px;border-top:1px solid #dce1dc}
.baseline-map .map-key{display:inline-flex;align-items:center;gap:7px;font-size:.85rem;color:#354c45}
.baseline-map .map-key i{width:12px;height:12px;border-radius:50%;display:inline-block}
.baseline-map .map-notes{padding:4px 24px 20px;font-size:.85rem;line-height:1.55}
.baseline-map .map-cases{display:flex;gap:6px 16px;flex-wrap:wrap;list-style:none;padding:0;margin:12px 0 4px}
.baseline-map .map-cases a{color:#235b4f;text-decoration:underline;text-underline-offset:3px}
.baseline-map .map-empty{padding:20px 24px;background:#f3f5ee}
.baseline-map .map-marker:focus circle,.baseline-map .map-marker:hover circle{stroke:#132f2b;stroke-width:3}
.baseline-map svg text{font-family:system-ui,-apple-system,'Segoe UI',sans-serif}
@media(max-width:600px){.baseline-map .map-heading{padding:16px}.baseline-map .map-notes,.baseline-map .map-legend{padding-left:16px;padding-right:16px}}
</style>"""


def _esc(value) -> str:
    return html.escape(str(value), quote=True)


def _coordinate(value):
    try:
        if isinstance(value, dict):
            lat, lon = float(value["lat"]), float(value["lon"])
        else:
            lat, lon = map(float, value)
    except (KeyError, TypeError, ValueError):
        return None
    if not (math.isfinite(lat) and math.isfinite(lon) and -90 <= lat <= 90 and -180 <= lon <= 180):
        return None
    return lat, lon


def _segments(points):
    segment = []
    for point in points:
        if point is None:
            if len(segment) > 1:
                yield segment
            segment = []
        else:
            segment.append(point)
    if len(segment) > 1:
        yield segment


def render_map(rows: list[dict], locations: dict, geometries: list[dict], readings: dict | None = None) -> str:
    """Render filtered baseline rows as linked origin markers and destination context.

    A single origin with different outcome statuses gets a mixed marker. Every case
    remains linked below the map; a marker links to the first case at that origin.
    Values and labels are escaped. Only the supplied rows influence outcome markers.
    """
    readings = readings or {}
    heading = (
        '<section class="baseline-map" aria-label="Geographic baseline map">'
        '<div class="map-heading"><h2>Where the checked outings start</h2>'
        '<p>Selected modelled outings, plotted at published stop coordinates.</p></div>'
    )
    if not rows:
        return _CSS + heading + '<div class="map-empty">No outings match the current filters.</div></section>'

    groups, destinations = {}, set()
    for row in rows:
        outing = row["outing"]
        groups.setdefault(outing["origin"], []).append(row)
        destinations.update(destination["stop"] for destination in outing.get("destinations", []))
    named = {name: _coordinate(locations.get(name)) for name in set(groups) | destinations}
    missing = sorted(name for name, point in named.items() if point is None)
    paths = []
    for geometry in geometries:
        paths.append((geometry, [_coordinate(value) for value in geometry.get("coordinates", [])]))
    points = [point for point in named.values() if point is not None]
    if points:
        points += [point for _, path in paths for point in path if point is not None]

    legend = '<div class="map-legend" aria-label="Outcome legend">' + "".join(
        f'<span class="map-key"><i style="background:{color}" aria-hidden="true"></i>{text}</span>'
        for color, _, text in _STATUSES.values()
    ) + '<span class="map-key">◇ Selected destination stop</span></div>'
    missing_note = (
        '<p><strong>Not plotted — coordinates unavailable:</strong> '
        + "; ".join(_esc(label(name, readings)) for name in missing) + ".</p>"
    ) if missing else ""
    case_links = '<ul class="map-cases" aria-label="Inspect mapped cases">' + "".join(
        f'<li><a href="#case-{_esc(row["outing"]["outing_id"])}">{_esc(row["outing"]["outing_id"])}</a></li>'
        for row in rows
    ) + "</ul>"
    coverage_note = (
        '<p>Selected test outings, not town-wide coverage or population demand; not private resident itineraries. '
        'A stop marker is a representative pole location, not a checked home-to-stop walking connection. '
        'Route lines show published feed coverage across service days, not a selected journey or live service.</p>'
    )
    if not points:
        return (_CSS + heading + '<div class="map-empty">No mapped coordinates are available for these outings.</div>'
                + legend + '<div class="map-notes">' + missing_note + case_links + coverage_note + '</div></section>')

    mean_lat = sum(point[0] for point in points) / len(points)
    cos_lat = max(math.cos(math.radians(mean_lat)), 0.01)
    west, east = min(p[1] for p in points), max(p[1] for p in points)
    south, north = min(p[0] for p in points), max(p[0] for p in points)
    center_lat, center_lon = (south + north) / 2, (west + east) / 2
    # Equal scale in latitude and longitude-adjusted degrees; pad for labels/markers.
    scale = min(740 / max((east - west) * cos_lat, 0.002), 330 / max(north - south, 0.002))

    def project(point):
        lat, lon = point
        return 450 + (lon - center_lon) * cos_lat * scale, 240 - (lat - center_lat) * scale

    svg = [
        '<svg viewBox="0 0 900 480" role="img" aria-labelledby="baseline-map-title baseline-map-desc">',
        '<title id="baseline-map-title">Geographic map of selected baseline outings</title>',
        '<desc id="baseline-map-desc">North is up. Origin markers show calculated outcomes, '
        'and link to their case details. Missing coordinates are listed below the map.</desc>',
        '<rect x="54" y="36" width="792" height="398" rx="12" fill="#f9faf5" stroke="#dce3d8"/>',
    ]
    # Coordinate grid is computed through the same projection as the points.
    for i in range(5):
        x = 84 + i * 183
        lon = center_lon + (x - 450) / (cos_lat * scale)
        svg.append(f'<line x1="{x}" y1="54" x2="{x}" y2="416" stroke="#e2e8dc"/>')
        svg.append(f'<text x="{x}" y="451" text-anchor="middle" font-size="10" fill="#68796d">{lon:.3f}°</text>')
    for i in range(5):
        y = 70 + i * 83
        lat = center_lat + (240 - y) / scale
        svg.append(f'<line x1="72" y1="{y}" x2="828" y2="{y}" stroke="#e2e8dc"/>')
        svg.append(f'<text x="49" y="{y + 3}" text-anchor="end" font-size="10" fill="#68796d">{lat:.3f}°</text>')
    svg.extend([
        '<text x="450" y="471" text-anchor="middle" font-size="10" fill="#68796d">Longitude</text>',
        '<text x="12" y="240" transform="rotate(-90 12 240)" text-anchor="middle" font-size="10" fill="#68796d">Latitude</text>',
        '<path d="M810 94 L810 61 M804 70 L810 58 L816 70" fill="none" stroke="#2b4a40" stroke-width="2"/>',
        '<text x="810" y="50" text-anchor="middle" font-size="11" font-weight="700" fill="#2b4a40">North</text>',
    ])
    route_ids = sorted({str(geometry.get("route_id", "")) for geometry, _ in paths})
    seen, kinds = set(), set()
    for geometry, path in paths:
        kind = geometry.get("geometry_kind", "straight_stop_connections")
        kind = "gtfs_shape" if kind == "gtfs_shape" else "straight_stop_connections"
        route_id = str(geometry.get("route_id", ""))
        color = _ROUTES[route_ids.index(route_id) % len(_ROUTES)]
        for segment in _segments(path):
            key = route_id, kind, tuple(segment)
            if key in seen:
                continue
            seen.add(key)
            kinds.add(kind)
            coords = " ".join(f"{x:.2f},{y:.2f}" for x, y in map(project, segment))
            dash = ' stroke-dasharray="5 4"' if kind != "gtfs_shape" else ""
            svg.append(f'<polyline data-route="{_esc(route_id)}" data-geometry="{kind}" points="{coords}" '
                       f'fill="none" stroke="{color}" stroke-width="2.3" stroke-linejoin="round" opacity=".7"{dash}>'
                       f'<title>Route {_esc(route_id)} — {"published GTFS shape" if kind == "gtfs_shape" else "straight stop connections"}</title></polyline>')

    for name in sorted(destinations - set(groups)):
        point = named[name]
        if point is None:
            continue
        x, y = project(point)
        title = _esc(label(name, readings))
        svg.append(f'<g data-destination="{_esc(name)}"><title>Destination: {title}</title>'
                   f'<path d="M{x:.2f} {y - 7:.2f} L{x + 7:.2f} {y:.2f} L{x:.2f} {y + 7:.2f} L{x - 7:.2f} {y:.2f} Z" '
                   'fill="#fffdf4" stroke="#476957" stroke-width="2"/>'
                   f'<text x="{x + 12:.2f}" y="{y + 4:.2f}" font-size="11" fill="#355246" '
                   f'paint-order="stroke" stroke="#f9faf5" stroke-width="4" stroke-linejoin="round">{title}</text></g>')

    for name, cases in sorted(groups.items()):
        point = named[name]
        if point is None:
            continue
        statuses = {row["result"].get("status", "unable_to_determine") for row in cases}
        status = next(iter(statuses)) if len(statuses) == 1 else "mixed"
        if status not in _STATUSES:
            status = "unable_to_determine"
        color, symbol, status_text = _STATUSES[status]
        x, y = project(point)
        title = _esc(label(name, readings))
        case_id = cases[0]["outing"]["outing_id"]
        text_x, anchor = (x + 19, "start") if x < 650 else (x - 19, "end")
        svg.append(f'<a class="map-marker" href="#case-{_esc(case_id)}" tabindex="0" '
                   f'aria-label="{title}: {status_text}; {len(cases)} checked outing(s). Inspect case {_esc(case_id)}.">'
                   f'<g data-origin="{_esc(name)}" data-status="{status}" data-lat="{point[0]:g}" data-lon="{point[1]:g}" '
                   f'data-x="{x:.2f}" data-y="{y:.2f}"><title>{title}: {status_text} ({len(cases)} checks)</title>'
                   f'<circle cx="{x:.2f}" cy="{y:.2f}" r="13" fill="{color}" stroke="white" stroke-width="2.5"/>'
                   f'<text x="{x:.2f}" y="{y + 4:.2f}" text-anchor="middle" font-size="12" font-weight="700" fill="white">{symbol}</text>'
                   f'<text x="{text_x:.2f}" y="{y - 5:.2f}" text-anchor="{anchor}" font-size="12" font-weight="600" '
                   f'fill="#233e34" paint-order="stroke" stroke="#f9faf5" stroke-width="4" stroke-linejoin="round">{title}</text></g></a>')
    svg.append("</svg>")
    geometry_notes = []
    if "gtfs_shape" in kinds:
        geometry_notes.append("Published GTFS route shapes are shown as solid lines.")
    if "straight_stop_connections" in kinds:
        geometry_notes.append("Straight stop connections are dashed; these are not road geometry.")
    geometry_note = "<p>" + " ".join(geometry_notes) + "</p>" if geometry_notes else ""
    return (_CSS + heading + "".join(svg) + legend + '<div class="map-notes">'
            + geometry_note + missing_note + case_links + coverage_note + '</div></section>')
