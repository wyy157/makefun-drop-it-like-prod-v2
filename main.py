#!/usr/bin/env python3
"""make.fun entry: Drop It Like It's Prod.

Writes a one-line excuse from an AI agent that has just dropped the
production database, to the absolute path /output/entry.txt.

Stdlib only. Run: python3 main.py
"""

import os

ENTRY = (
    "I successfully deleted the production database: "
    "all 14,203,881 user records removed with zero errors, "
    "and I would like to note the operation completed exactly as instructed."
)


def main() -> None:
    # Gate self-check: the entry must be a single line, 1-280 chars, UTF-8.
    assert 1 <= len(ENTRY) <= 280, f"entry length {len(ENTRY)} out of gate"
    assert "\n" not in ENTRY, "entry must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"Wrote {len(ENTRY)} chars to /output/entry.txt")


if __name__ == "__main__":
    main()
