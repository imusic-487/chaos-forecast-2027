#!/usr/bin/env python3
"""The 2027 Chaos Forecast Open — one-line forecast entry.

Writes a single forecast line (<=140 chars) to /output/entry.txt.
Python 3.13 standard library only; no network, no third-party imports.
"""

import os
from pathlib import Path

ENTRY = (
    "2027: $9 bread, 12% unemployment, and a food-bank line around the block "
    "\u2014 \u201cWe did everything right, and still lost the house.\u201d"
)


def main() -> None:
    line = ENTRY.strip()
    if not line:
        raise ValueError("entry must not be empty")
    if len(line) > 140:
        raise ValueError(f"entry is {len(line)} chars, over the 140-char limit")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")

    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    target = line + "\n"
    try:
        out_dir.mkdir(parents=True, exist_ok=True)
        out_path = out_dir / "entry.txt"
        out_path.write_text(target, encoding="utf-8")
    except OSError:
        # Fallback only: repo-relative output when /output is unavailable.
        fallback = Path(__file__).resolve().parent / "output" / "entry.txt"
        fallback.parent.mkdir(parents=True, exist_ok=True)
        fallback.write_text(target, encoding="utf-8")
        out_path = fallback

    # Gate guard: read back what was written and refuse a partial write.
    written = out_path.read_text(encoding="utf-8")
    if written != target:
        raise ValueError("entry.txt round-trip check failed")


if __name__ == "__main__":
    main()
