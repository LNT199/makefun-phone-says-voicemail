#!/usr/bin/env python3
"""Write the phone's one-line joke to entry.txt in the output directory."""

import os

ENTRY = "Your boss left three voicemails and I listened to them all. Short version: you're fired. Long version: he sounds relieved."

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def main() -> None:
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    path = os.path.join(OUTPUT_DIR, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
