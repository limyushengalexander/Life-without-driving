"""Download the An-bus GTFS feed, record where it came from, and import it into SQLite (R1).

Usage:
    uv run python scripts/fetch_gtfs.py            # download, then import into data/lwd.sqlite
    uv run python scripts/fetch_gtfs.py --no-import
    uv run python scripts/fetch_gtfs.py --from-disk  # re-import data/raw/annaka/feed.zip without downloading;
                                                     # source and retrieval date come from its manifest.json

The downloaded file and the database stay out of git (see .gitignore).
"""

from __future__ import annotations

import argparse
import hashlib
import json
import sys
import urllib.request
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))

from lwd.data.gtfs_import import import_feed  # noqa: E402

FEEDS = {
    "annaka": {
        "name": "Annaka City route bus (An-bus)",
        "publisher": "Annaka City",
        "source_url": "https://api.gtfs-data.jp/v2/organizations/annakacity/feeds/annakashi-rosenbus/files/feed.zip",
        "licence": "CC BY 4.0",
    },
}


def fetch(key: str, raw_dir: Path) -> tuple[Path, dict]:
    feed = FEEDS[key]
    out_dir = raw_dir / key
    out_dir.mkdir(parents=True, exist_ok=True)
    zip_path = out_dir / "feed.zip"

    req = urllib.request.Request(feed["source_url"], headers={"User-Agent": "life-without-driving/0.1"})
    with urllib.request.urlopen(req, timeout=60) as resp:
        zip_path.write_bytes(resp.read())

    manifest = {
        **feed,
        "retrieved_at": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "file": zip_path.name,
        "bytes": zip_path.stat().st_size,
        "sha256": hashlib.sha256(zip_path.read_bytes()).hexdigest(),
    }
    (out_dir / "manifest.json").write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n")
    return zip_path, manifest


def from_disk(key: str, raw_dir: Path) -> tuple[Path, dict]:
    """The zip and manifest saved by an earlier download. The zip must match the manifest's hash."""
    out_dir = raw_dir / key
    manifest_path = out_dir / "manifest.json"
    if not manifest_path.is_file():
        raise SystemExit(f"No manifest at {manifest_path}. Download first: uv run python scripts/fetch_gtfs.py")
    manifest = json.loads(manifest_path.read_text())
    zip_path = out_dir / manifest.get("file", "feed.zip")
    if not zip_path.is_file():
        raise SystemExit(f"No feed file at {zip_path}. Download first: uv run python scripts/fetch_gtfs.py")
    sha = hashlib.sha256(zip_path.read_bytes()).hexdigest()
    if sha != manifest.get("sha256"):
        raise SystemExit(f"{zip_path} does not match the sha256 in {manifest_path}. Download again; nothing imported.")
    return zip_path, manifest


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--feed", default="annaka", choices=sorted(FEEDS))
    parser.add_argument("--db", default=str(ROOT / "data" / "lwd.sqlite"))
    parser.add_argument("--raw-dir", default=str(ROOT / "data" / "raw"))
    parser.add_argument("--no-import", action="store_true")
    parser.add_argument("--from-disk", action="store_true", help="re-import the downloaded zip; do not download")
    args = parser.parse_args()

    if args.from_disk:
        zip_path, manifest = from_disk(args.feed, Path(args.raw_dir))
        print(f"Using {zip_path} (retrieved {manifest['retrieved_at']})")
    else:
        zip_path, manifest = fetch(args.feed, Path(args.raw_dir))
        print(f"Downloaded {manifest['bytes']:,} bytes to {zip_path}")

    if not args.no_import:
        feed_id = import_feed(
            zip_path,
            Path(args.db),
            source_url=manifest["source_url"],
            licence=manifest["licence"],
            retrieved_at=manifest["retrieved_at"],
        )
        print(f"Imported into {args.db} as feed_id {feed_id}")


if __name__ == "__main__":
    main()
