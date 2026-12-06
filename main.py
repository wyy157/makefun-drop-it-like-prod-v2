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
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"Wrote {len(ENTRY)} chars to /output/entry.txt")


if __name__ == "__main__":
    main()
