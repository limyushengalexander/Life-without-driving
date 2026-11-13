"""Download the An-bus GTFS feed, record where it came from, and import it into SQLite (R1).

Usage:
    uv run python scripts/fetch_gtfs.py            # download, then import into data/lwd.sqlite
    uv run python scripts/fetch_gtfs.py --no-import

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


def fetch(key: str) -> tuple[Path, dict]:
    feed = FEEDS[key]
    out_dir = ROOT / "data" / "raw" / key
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


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--feed", default="annaka", choices=sorted(FEEDS))
    parser.add_argument("--db", default=str(ROOT / "data" / "lwd.sqlite"))
    parser.add_argument("--no-import", action="store_true")
    args = parser.parse_args()

    zip_path, manifest = fetch(args.feed)
    print(f"Downloaded {manifest['bytes']:,} bytes to {zip_path.relative_to(ROOT)}")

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
