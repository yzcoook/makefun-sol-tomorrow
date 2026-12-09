#!/usr/bin/env python3
"""Write one line -- an exact SOL/USD price call for tomorrow -- to /output/entry.txt.

Stdlib only, no network, deterministic: the same line every run.
"""

import os

LINE = "SOL closes tomorrow at $66.00 as negative funding forces shorts to cover through $63.85, detonating stops parked above today's $63.27 high."

# The gate requires one line of 1-160 characters: refuse to write anything else.
assert "\n" not in LINE and 1 <= len(LINE) <= 160, "entry line must be a single line of 1-160 characters"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
