"""Serve the local resident and planner demo at http://localhost:8000.

Usage: python scripts/serve.py [--db data/lwd.sqlite] [--store data/app.sqlite] [--feed-id ID] [--port 8000] [--romaji]
Local use only: it listens on 127.0.0.1. Stop it with Ctrl+C.
"""

from __future__ import annotations

import argparse
import os
import socket
import sys
from pathlib import Path
from wsgiref.simple_server import WSGIRequestHandler, make_server

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))

from lwd.web.app import make_app
from lwd.explain import client_from_env, read_env_file


class LocalRequestHandler(WSGIRequestHandler):
    """Expire idle browser connections without changing serial app execution."""

    timeout = 2.0

    def handle(self) -> None:
        try:
            super().handle()
        except socket.timeout:
            # Browsers may connect before sending a request. Free the only
            # request handler so another tab or request can reach the app.
            pass


def create_server(app, *, port: int = 8000):
    return make_server("127.0.0.1", port, app, handler_class=LocalRequestHandler)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--db", default=str(ROOT / "data" / "lwd.sqlite"))
    parser.add_argument("--store", default=str(ROOT / "data" / "app.sqlite"), help="local accounts and prepared baseline store")
    parser.add_argument("--feed-id", help="select a timetable feed when the database holds more than one")
    parser.add_argument("--port", type=int, default=8000)
    parser.add_argument("--romaji", action="store_true", help="show romanized stop readings (class demo)")
    args = parser.parse_args()

    settings = {**read_env_file(ROOT / '.env'), **{k: v for k, v in os.environ.items() if k.startswith('LWD_AI_')}}
    ai, _ = client_from_env(settings)
    app = make_app(Path(args.db), ROOT / "outings", romaji=args.romaji,
                   store_path=Path(args.store), feed_id=args.feed_id, ai=ai)
    with create_server(app, port=args.port) as server:
        print(f"Open http://localhost:{args.port}/resident or /planner  (Ctrl+C to stop)")
        server.serve_forever()


if __name__ == "__main__":
    main()
