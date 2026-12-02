#!/usr/bin/env python3
"""Sell Sunscreen to a Vampire — make.fun bounty entry.

Writes the one-line entry to /output/entry.txt.
Python 3.13 stdlib only. No trailing newline: the file holds exactly the
entry line, byte for byte (smaller size also helps the byte tie-break).
"""

import os

ENTRY = "I'm a vampire. This SPF 50 sunscreen got me through my son's noon graduation: two hours in the sun, front row, and I cried at the speeches instead of catching fire."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
