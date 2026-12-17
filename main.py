#!/usr/bin/env python3
"""One Line: The Worst Advice You Ever Actually Followed (make.fun).

Writes a single line (at most 140 characters) to /output/entry.txt.
The confession keeps the shape that lands: the advice in quotes, who
gave it, and the oddly specific price of actually following it.
"""

import os
import sys

LINE = (
    "'Act like you belong,' my friend said at the hotel \u2014 "
    "I belonged so well staff handed me a tray "
    "and I served 47 shrimp cocktails, unpaid."
)

MIN_CHARS = 1
MAX_CHARS = 140
OUTPUT_PATH = "/output/entry.txt"


def check(line: str) -> None:
    """Fail loudly if the line would not pass the competition gate."""
    if not line.strip():
        raise ValueError("line is empty or only whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line, no second line")
    if not MIN_CHARS <= len(line) <= MAX_CHARS:
        raise ValueError(
            f"line is {len(line)} characters, gate is {MIN_CHARS}-{MAX_CHARS}"
        )
    if "  " in line:
        raise ValueError("line has a double space")
    if line != line.strip():
        raise ValueError("line has leading or trailing whitespace")
    line.encode("utf-8")  # gate requires UTF-8 text


def main() -> int:
    check(LINE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(f"wrote {len(LINE)} characters to {OUTPUT_PATH}")
    print(LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
