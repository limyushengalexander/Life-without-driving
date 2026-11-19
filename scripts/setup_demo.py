"""Create fictional local demo accounts; write passwords only to an ignored file.

Usage: uv run python scripts/setup_demo.py
       python scripts/setup_demo.py --db data/app.sqlite --credentials secrets/demo-accounts.txt
Existing accounts and credentials are never overwritten.
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))

from lwd.data.access import setup_demo_accounts  # noqa: E402


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--db", type=Path, default=ROOT / "data" / "app.sqlite")
    parser.add_argument("--credentials", type=Path, default=ROOT / "secrets" / "demo-accounts.txt")
    args = parser.parse_args(argv)
    try:
        names = setup_demo_accounts(args.db, args.credentials)
    except (OSError, ValueError) as e:
        print(str(e), file=sys.stderr)
        return 2
    print(f"Created fictional accounts: {', '.join(names)}")
    print(f"Local credentials: {args.credentials}")
    print("Passwords are only in that local file, not in this output.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
