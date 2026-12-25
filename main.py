#!/usr/bin/env python3
"""Write the one-line cat-shoes excuse to /output/entry.txt.

Gate (RULES.txt): UTF-8 text of 1 to 159 characters, not only whitespace.
Standard library only; no input, no network.
"""

import os

LINE = (
    "Sorry, late for the 9:00 standup: Pickle sat on my shoes at 8:43, "
    "purred when I begged, then sat harder—apparently 'please' is cat "
    "for 'add weight.'"
)


def check(line: str) -> str:
    """Return the line if it passes the gate, else raise."""
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not 1 <= len(line) <= 159:
        raise ValueError(f"entry is {len(line)} characters, gate is 1-159")
    if not line.strip():
        raise ValueError("entry is only whitespace")
    return line


def main() -> None:
    line = check(LINE)
    os.makedirs("/output", exist_ok=True)
    tmp = "/output/.entry.txt.tmp"
    with open(tmp, "w", encoding="utf-8") as fh:
        fh.write(line)
    os.replace(tmp, "/output/entry.txt")


if __name__ == "__main__":
    main()
