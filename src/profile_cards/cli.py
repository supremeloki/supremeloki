"""``python -m profile_cards --out out``"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

from .cards import ATTEMPTS, CardError, DELAY_SECONDS, collect


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="profile_cards", description=__doc__)
    parser.add_argument("--out", default="out", type=Path, help="where the cards are written")
    parser.add_argument("--attempts", default=ATTEMPTS, type=int)
    parser.add_argument("--delay", default=DELAY_SECONDS, type=float, help="seconds between attempts")
    args = parser.parse_args(argv)

    try:
        written = collect(args.out, attempts=args.attempts, delay=args.delay)
    except CardError as error:
        print(f"rejected: {error}", file=sys.stderr)
        return 1

    for name, size in written.items():
        print(f"ok: {args.out / name} ({size} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
