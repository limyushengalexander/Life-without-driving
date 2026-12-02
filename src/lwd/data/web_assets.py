"""Read only the explicitly published local map assets; never resolve a request path."""

from pathlib import Path


_STATIC = Path(__file__).resolve().parents[1] / "web" / "static"
_ASSETS = {
    "/assets/map.js": ("text/javascript; charset=utf-8", "map.js"),
    "/assets/leaflet.js": ("text/javascript; charset=utf-8", "vendor/leaflet/leaflet.js"),
    "/assets/leaflet.css": ("text/css; charset=utf-8", "vendor/leaflet/leaflet.css"),
    **{
        "/assets/images/" + name: ("image/png", "vendor/leaflet/images/" + name)
        for name in ("layers.png", "layers-2x.png", "marker-icon.png", "marker-icon-2x.png", "marker-shadow.png")
    },
}


def read_web_asset(path: str) -> tuple[str, bytes] | None:
    """Return a public MIME/body pair, or None without filesystem access for any other URL."""
    asset = _ASSETS.get(path)
    if asset is None:
        return None
    content_type, relative = asset
    return content_type, (_STATIC / relative).read_bytes()
