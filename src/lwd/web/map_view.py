"""Geographic views of the published feed; pure presentation, no server-side I/O.

Published stop coordinates and GTFS shapes supply geography. The latitude-adjusted
equirectangular projection is for a local study area, not global navigation. Missing
locations are omitted and named. Route lines show feed coverage, not the particular
vehicle a resident would take. The SVG works offline, without tile requests or scripts.
The combined map supplies public vectors to a street basemap, with the SVG as its
offline fallback. The earlier separate OpenStreetMap embed remains compatible.
"""

from __future__ import annotations

import html
import json
import math
from urllib.parse import urlencode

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
.baseline-map .map-key i.map-line{width:28px;height:0;border-top:3px solid;border-radius:0}
.baseline-map .map-notes{padding:4px 24px 20px;font-size:.85rem;line-height:1.55}
.baseline-map .map-cases{display:flex;gap:6px 16px;flex-wrap:wrap;list-style:none;padding:0;margin:12px 0 4px}
.baseline-map .map-cases a{color:#235b4f;text-decoration:underline;text-underline-offset:3px}
.baseline-map .map-empty{padding:20px 24px;background:#f3f5ee}
.baseline-map .map-marker:focus circle,.baseline-map .map-marker:hover circle{stroke:#132f2b;stroke-width:3}
.baseline-map .map-stop text{visibility:hidden;pointer-events:none}
.baseline-map .map-stop:hover text,.baseline-map .map-stop:focus text{visibility:visible}
.baseline-map .map-stop:hover circle,.baseline-map .map-stop:focus circle{fill:#193d36;stroke:#193d36;stroke-width:3}
.baseline-map .map-route:hover,.baseline-map .map-route:focus{opacity:1;stroke-width:4}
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


def _web_coordinate(value):
    try:
        point = _coordinate(value)
    except OverflowError:
        return None
    return point if point is not None and abs(point[0]) <= 85.05112878 else None


def render_combined_map(locations: dict, geometries: list[dict], readings: dict | None = None) -> str:
    """One public route/stop map, progressively enhanced with a street background.

    Only allowlisted public fields enter the JSON. Unsupported points remain
    missing, and route gaps are never joined. No outing rows are accepted.
    """
    readings = readings or {}
    named = {name: _web_coordinate(value) for name, value in sorted(locations.items())}
    stops = [{"name": name, "label": label(name, readings), "lat": point[0], "lon": point[1]}
             for name, point in named.items() if point is not None]
    missing = [label(name, readings) for name, point in named.items() if point is None]
    segments = set()
    for geometry in geometries:
        route_id = str(geometry.get("route_id", ""))
        kind = "gtfs_shape" if geometry.get("geometry_kind") == "gtfs_shape" else "straight_stop_connections"
        coordinates = geometry.get("coordinates", [])
        if not isinstance(coordinates, (list, tuple)):
            continue
        for segment in _segments(_web_coordinate(point) for point in coordinates):
            segments.add((route_id, kind, tuple(segment)))
    colors = {route: _ROUTES[index % len(_ROUTES)]
              for index, route in enumerate(sorted({route for route, _, _ in segments}))}
    paths = [{"route_id": route, "color": colors[route], "geometry_kind": kind,
              "coordinates": [list(point) for point in points]}
             for route, kind, points in sorted(segments)]
    payload = _esc(json.dumps({"paths": paths, "stops": stops, "missing": missing},
                             ensure_ascii=False, allow_nan=False, separators=(",", ":")))
    fallback = render_map([], named, paths, readings, show_outings=False)
    legend = '<div class="map-legend" aria-label="Route legend">' + "".join(
        f'<span class="map-key"><i class="map-line" style="border-color:{color}" aria-hidden="true"></i>'
        + _esc("Route " + route if route else "Unnamed route") + '</span>' for route, color in colors.items())
    if stops:
        legend += '<span class="map-key"><i class="map-stop-key" aria-hidden="true"></i>Published stop</span>'
    legend += '</div>'
    missing_note = ('<p><strong>Not plotted — coordinates unavailable or outside the supported map area:</strong> '
                    + '; '.join(_esc(name) for name in missing) + '.</p>') if missing else ''
    return (
        '<link rel="stylesheet" href="/assets/leaflet.css">'
        '<script defer src="/assets/leaflet.js"></script><script defer src="/assets/map.js"></script>'
        '<style>.combined-map{margin:24px 0;border:1px solid #dce1dc;border-radius:18px;overflow:hidden;background:#fbfcf8}'
        '.combined-map .map-heading,.combined-map>.map-notes{padding:16px 24px}'
        '.combined-map .map-heading h2{margin:0 0 7px;color:#193d36}.combined-map p{color:#4c615b}'
        '.combined-map .interactive-map{height:520px;width:100%;isolation:isolate}'
        '.combined-map [hidden]{display:none!important}'
        '.combined-map>.map-legend{display:flex;gap:10px 20px;flex-wrap:wrap;padding:12px 24px;border-top:1px solid #dce1dc}'
        '.combined-map>.map-legend .map-key{display:inline-flex;align-items:center;gap:7px;font-size:.85rem}'
        '.combined-map .map-line{width:28px;height:0;border-top:3px solid}'
        '.combined-map .map-stop-key{width:8px;height:8px;border:1px solid #476957;border-radius:50%;background:#fbfcf8}'
        '.combined-map .map-fallback .baseline-map{margin:0;border:0;border-radius:0}'
        '.combined-map .map-fallback .map-heading,.combined-map .map-fallback .map-legend,'
        '.combined-map .map-fallback .map-notes{display:none}'
        '@media(max-width:600px){.combined-map .interactive-map{height:400px}'
        '.combined-map .map-heading,.combined-map>.map-notes,.combined-map>.map-legend{padding-left:16px;padding-right:16px}}'
        '</style><section class="combined-map" aria-label="Published routes and stops">'
        '<div class="map-heading"><h2>Routes and stops</h2>'
        '<p>Explore the published routes and stops on a street map. Select a stop or route to read its name.</p>'
        '<button type="button" class="map-reset" hidden>Reset map view</button>'
        '<p class="map-status" role="status" aria-live="polite">Street background needs an internet connection. '
        'The route-and-stop view remains available offline.</p></div>'
        + f'<div class="interactive-map" hidden data-public-map="{payload}" role="region" '
        'aria-label="Interactive street map with published routes and stops"></div>'
        + '<div class="map-fallback">' + fallback + '</div>' + legend
        + '<div class="map-notes"><p>© <a href="https://www.openstreetmap.org/copyright" '
        'target="_blank" rel="noopener noreferrer">OpenStreetMap contributors</a> · '
        '<a href="https://www.openstreetmap.org/" target="_blank" rel="noopener noreferrer">Open OpenStreetMap</a></p>'
        '<p>Published GTFS route shapes are solid lines. Straight stop connections are dashed; these are not road geometry.</p>'
        + missing_note
        + '<p>Route lines show published feed coverage across service days, not a selected journey or live service. '
        'A stop marker is a representative pole location, not a checked walking connection. '
        'This map covers the selected feed, not town-wide coverage or population demand.</p></div></section>'
    )


def render_street_map(locations: dict) -> str:
    """Embed street context bounded by public stops, never by private outing inputs.

    The official OpenStreetMap share iframe handles its own interactive map and
    attribution. Only a numeric bounding box leaves this page; no stop labels,
    resident details, journey results or credentials are included in its URL.
    Keep render_map alongside this optional network view as the offline alternative.
    """
    heading = '<section class="card street-map" aria-labelledby="street-map-heading"><h2 id="street-map-heading">Street map</h2>'
    # Web Mercator cannot display the poles. Omit unsupported locations rather
    # than silently move a published stop to a different latitude.
    latitude_limit = 85.05112878
    south = west = math.inf
    north = east = -math.inf
    for value in locations.values():
        point = _coordinate(value)
        if point is None or abs(point[0]) > latitude_limit:
            continue
        lat, lon = point
        south, north = min(south, lat), max(north, lat)
        west, east = min(west, lon), max(east, lon)
    if not math.isfinite(south):
        return heading + '<p>Street map unavailable: no valid published stop coordinates are available.</p></section>'

    latitude_padding = max((north - south) * 0.08, 0.005)
    longitude_padding = max((east - west) * 0.08, 0.005)
    south, north = max(-latitude_limit, south - latitude_padding), min(latitude_limit, north + latitude_padding)
    west, east = max(-180, west - longitude_padding), min(180, east + longitude_padding)
    # OpenStreetMap's bbox order is west, south, east, north.
    bbox = ",".join(f"{value:.8f}" for value in (west, south, east, north))
    embed_url = "https://www.openstreetmap.org/export/embed.html?" + urlencode({"bbox": bbox, "layer": "mapnik"})
    center_lat, center_lon = (south + north) / 2, (west + east) / 2
    mercator = lambda latitude: math.log(math.tan(math.pi / 4 + math.radians(latitude) / 2))
    span = max((east - west) / 360, (mercator(north) - mercator(south)) / (2 * math.pi))
    zoom = max(0, min(18, math.floor(math.log2(1 / span))))
    larger_url = f"https://www.openstreetmap.org/#map={zoom}/{center_lat:.6f}/{center_lon:.6f}"
    return (
        '<style>.street-map iframe{display:block;width:100%;height:420px;border:1px solid #dce1dc;'
        'border-radius:12px}.street-map .street-map-credit{font-size:.9rem}</style>'
        + heading
        + '<p>Explore roads and places around the published stops. This is geographic context, '
        'not a calculated journey or walking route.</p>'
        + f'<iframe src="{_esc(embed_url)}" title="OpenStreetMap street map around published stops" '
        'loading="lazy" referrerpolicy="no-referrer" sandbox="allow-scripts allow-same-origin allow-popups"></iframe>'
        + '<p class="street-map-credit">'
        + f'<a href="{_esc(larger_url)}" target="_blank" rel="noopener noreferrer">Open a larger street map</a>'
        + ' · <a href="https://www.openstreetmap.org/copyright" target="_blank" rel="noopener noreferrer">'
        '© OpenStreetMap contributors</a></p>'
        + '<p>This map needs an internet connection. If it does not load, '
        'the route-and-stop view remains available offline.</p></section>'
    )


def render_map(rows: list[dict], locations: dict, geometries: list[dict], readings: dict | None = None,
               *, show_outings: bool = True) -> str:
    """Render filtered baseline rows as linked origin markers and destination context.

    A single origin with different outcome statuses gets a mixed marker. Every case
    remains linked below the map; a marker links to the first case at that origin.
    Values and labels are escaped. Only the supplied rows influence outcome markers.
    With show_outings=False, show published routes and neutral stop dots instead;
    this geographic context does not change with the filtered outing rows.
    """
    readings = readings or {}
    map_title = "Geographic map of selected baseline outings" if show_outings else "Routes and stops in the selected feed"
    heading = (
        '<section class="baseline-map" aria-label="Geographic baseline map">'
        '<div class="map-heading"><h2>'
        + ("Where the checked outings start" if show_outings else "Routes and stops") + '</h2><p>'
        + ("Selected modelled outings, plotted at published stop coordinates." if show_outings else
           "Published routes and stop locations in the selected feed. Hover or focus a stop to read its name.")
        + '</p></div>'
    )
    if show_outings and not rows:
        return _CSS + heading + '<div class="map-empty">No outings match the current filters.</div></section>'

    groups, destinations = {}, set()
    for row in rows if show_outings else []:
        outing = row["outing"]
        groups.setdefault(outing["origin"], []).append(row)
        destinations.update(destination["stop"] for destination in outing.get("destinations", []))
    names = set(groups) | destinations if show_outings else set(locations)
    named = {name: _coordinate(locations.get(name)) for name in names}
    missing = sorted(name for name, point in named.items() if point is None)
    paths = []
    for geometry in geometries:
        paths.append((geometry, [_coordinate(value) for value in geometry.get("coordinates", [])]))
    points = [point for point in named.values() if point is not None]
    if points or not show_outings:
        points += [point for _, path in paths for point in path if point is not None]

    legend = ('<div class="map-legend" aria-label="Outcome legend">' + "".join(
        f'<span class="map-key"><i style="background:{color}" aria-hidden="true"></i>{text}</span>'
        for color, _, text in _STATUSES.values()
    ) + '<span class="map-key">◇ Selected destination stop</span></div>') if show_outings else ""
    missing_note = (
        '<p><strong>Not plotted — coordinates unavailable:</strong> '
        + "; ".join(_esc(label(name, readings)) for name in missing) + ".</p>"
    ) if missing else ""
    case_links = ('<ul class="map-cases" aria-label="Inspect mapped cases">' + "".join(
        f'<li><a href="#case-{_esc(row["outing"]["outing_id"])}">{_esc(row["outing"]["outing_id"])}</a></li>'
        for row in rows
    ) + "</ul>") if show_outings else ""
    coverage_note = (
        '<p>' + ('Selected test outings, not town-wide coverage or population demand; not private resident itineraries. '
                 if show_outings else 'Map of the selected feed, not town-wide coverage or population demand. '
                 'Outing results are listed in the table below. ')
        + 'A stop marker is a representative pole location, not a checked home-to-stop walking connection. '
        'Route lines show published feed coverage across service days, not a selected journey or live service.</p>'
    )
    if not points:
        return (_CSS + heading + '<div class="map-empty">No mapped coordinates are available'
                + (' for these outings.' if show_outings else ' in the supplied feed.') + '</div>'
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
        f'<title id="baseline-map-title">{map_title}</title>',
        '<desc id="baseline-map-desc">North is up. '
        + ('Origin markers show calculated outcomes, and link to their case details. ' if show_outings else
           'Small neutral circles mark published stops, not outing outcomes. Focus a stop to read its name. '
           'Route colours are identified in the legend; solid lines are published shapes and dashed lines are schematic. ')
        + 'Missing coordinates are listed below the map.</desc>',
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
    seen, kinds, routes_drawn = set(), set(), {}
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
            routes_drawn[route_id] = color
            coords = " ".join(f"{x:.2f},{y:.2f}" for x, y in map(project, segment))
            dash = ' stroke-dasharray="5 4"' if kind != "gtfs_shape" else ""
            route_label = "Route " + route_id if route_id else "Unnamed route"
            geometry_label = "published GTFS shape" if kind == "gtfs_shape" else "straight stop connections"
            svg.append(f'<polyline class="map-route" tabindex="0" aria-label="{_esc(route_label)} — {geometry_label}" '
                       f'data-route="{_esc(route_id)}" data-geometry="{kind}" points="{coords}" '
                       f'fill="none" stroke="{color}" stroke-width="2.3" stroke-linejoin="round" opacity=".7"{dash}>'
                       f'<title>{_esc(route_label)} — {geometry_label}</title></polyline>')

    if not show_outings:
        for name, point in sorted(named.items()):
            if point is None:
                continue
            x, y = project(point)
            title = _esc(label(name, readings))
            text_x, anchor = (x + 10, "start") if x < 650 else (x - 10, "end")
            svg.append(f'<g class="map-stop" data-stop="{_esc(name)}" tabindex="0" aria-label="Stop: {title}">'
                       f'<title>Stop: {title}</title>'
                       f'<circle cx="{x:.2f}" cy="{y:.2f}" r="3.5" fill="#fbfcf8" stroke="#476957" stroke-width="1.3"/>'
                       f'<text x="{text_x:.2f}" y="{y - 7:.2f}" text-anchor="{anchor}" font-size="12" font-weight="600" '
                       f'fill="#193d36" paint-order="stroke" stroke="#fbfcf8" stroke-width="4" stroke-linejoin="round">{title}</text></g>')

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
    route_legend = '<div class="map-legend" aria-label="Route legend">' + "".join(
        f'<span class="map-key"><i class="map-line" style="border-color:{color}" aria-hidden="true"></i>'
        + _esc("Route " + route_id if route_id else "Unnamed route") + '</span>'
        for route_id, color in sorted(routes_drawn.items())
    )
    if not show_outings and any(point is not None for point in named.values()):
        route_legend += '<span class="map-key"><i style="background:#fbfcf8;border:1px solid #476957" aria-hidden="true"></i>Published stop</span>'
    route_legend += '</div>'
    geometry_notes = []
    if "gtfs_shape" in kinds:
        geometry_notes.append("Published GTFS route shapes are shown as solid lines.")
    if "straight_stop_connections" in kinds:
        geometry_notes.append("Straight stop connections are dashed; these are not road geometry.")
    if not show_outings and not any(point is not None for point in named.values()):
        geometry_notes.append("No published stop locations are available; the supplied route geometry is shown.")
    geometry_note = "<p>" + " ".join(geometry_notes) + "</p>" if geometry_notes else ""
    return (_CSS + heading + "".join(svg) + route_legend + legend + '<div class="map-notes">'
            + geometry_note + missing_note + case_links + coverage_note + '</div></section>')
