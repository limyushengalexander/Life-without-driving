"""Only pinned public map assets may be read through the web asset boundary."""

import base64
import hashlib
from pathlib import Path

import pytest

from lwd.data import web_assets


@pytest.mark.parametrize("path", [
    "/assets/../.env", "/assets/%2e%2e/.env", "/assets/%252e%252e/.env",
    "/assets/..\\.env", "/assets/leaflet.js/../../data/app.sqlite",
    "/assets/leaflet.js?file=.env", "/ASSETS/leaflet.js", "/assets/leaflet.js\x00",
    "/assets/vendor/leaflet/LICENSE", "/data/app.sqlite", "/assets/map.js.map",
    "https://example.org/assets/map.js", "/assets//map.js", "assets/map.js",
])
def test_unknown_or_traversal_paths_never_read_a_file(path, monkeypatch):
    def forbidden_read(self):
        pytest.fail("A non-allowlisted path reached the filesystem")
    monkeypatch.setattr(Path, "read_bytes", forbidden_read)
    assert web_assets.read_web_asset(path) is None


@pytest.mark.parametrize("path,mime,sha256", [
    # Official GitHub release archive includes the release commit in its preserved header.
    ("/assets/leaflet.js", "text/javascript; charset=utf-8", "hdRVtFIkFfa63EKg59F8kZ0QA0fWuJWL0Nxzj97NbVA="),
    ("/assets/leaflet.css", "text/css; charset=utf-8", "p4NxAoJBhIIN+hmNHrzRCf9tD/miZyoHS5obTRR9BMY="),
])
def test_leaflet_bytes_match_the_official_1_9_4_integrity_hashes(path, mime, sha256):
    content_type, body = web_assets.read_web_asset(path)
    assert content_type == mime
    assert base64.b64encode(hashlib.sha256(body).digest()).decode("ascii") == sha256
    if path == "/assets/leaflet.js":
        # The archive and the official install-page CDN bytes differ only by this header suffix.
        # Normalize in memory for verification; retain the original vendor file unchanged.
        normalized = body.replace(b"1.9.4+v1.d15112c", b"1.9.4", 1)
        assert base64.b64encode(hashlib.sha256(normalized).digest()).decode("ascii") == "20nQCchB9co0qIjJZRGuk2/Z9VM+kNiyxNV1lvTlZBo="


def test_leaflet_license_and_version_notice_are_preserved():
    vendor = Path(web_assets.__file__).resolve().parents[1] / "web" / "static" / "vendor" / "leaflet"
    licence = (vendor / "LICENSE").read_text(encoding="utf-8")
    assert "BSD 2-Clause License" in licence
    assert "Copyright (c) 2010-2023, Volodymyr Agafonkin" in licence
    assert "Copyright (c) 2010-2011, CloudMade" in licence
    assert "THIS SOFTWARE IS PROVIDED" in licence
    assert b"Leaflet 1.9.4" in web_assets.read_web_asset("/assets/leaflet.js")[1][:500]


def test_local_bootstrap_and_css_images_have_explicit_content_types():
    content_type, body = web_assets.read_web_asset("/assets/map.js")
    assert content_type == "text/javascript; charset=utf-8" and body
    for filename in ("layers.png", "layers-2x.png", "marker-icon.png", "marker-icon-2x.png", "marker-shadow.png"):
        content_type, body = web_assets.read_web_asset("/assets/images/" + filename)
        assert content_type == "image/png" and body.startswith(b"\x89PNG\r\n\x1a\n")
