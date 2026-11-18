"""Serve the minimal local web page (resident form and planner table) at http://localhost:8000.

Usage: uv run python scripts/serve.py [--db data/lwd.sqlite] [--port 8000] [--romaji]
Local use only: it listens on 127.0.0.1. Stop it with Ctrl+C.
"""

from __future__ import annotations

import argparse
from pathlib import Path
from wsgiref.simple_server import make_server

from lwd.web.app import make_app

ROOT = Path(__file__).resolve().parent.parent


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--db", default=str(ROOT / "data" / "lwd.sqlite"))
    parser.add_argument("--port", type=int, default=8000)
    parser.add_argument("--romaji", action="store_true", help="show romanized stop readings (class demo)")
    args = parser.parse_args()

    app = make_app(Path(args.db), ROOT / "outings", romaji=args.romaji)
    with make_server("127.0.0.1", args.port, app) as server:
        print(f"Open http://localhost:{args.port}/resident or /planner  (Ctrl+C to stop)")
        server.serve_forever()


if __name__ == "__main__":
    main()
