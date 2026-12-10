#!/usr/bin/env python3
"""The Printer Excuse Open (round 2) — writes one excuse line to /output/entry.txt.

Deterministic, no network, no input. The line is a single sentence: the office
printer, afraid of being replaced, sabotages the one document that matters.
"""

import os

LINE = (
    "It printed my resignation letter without a fuss, then shredded my promotion "
    "offer the day it heard the new printer is its replacement."
)


def main() -> int:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
