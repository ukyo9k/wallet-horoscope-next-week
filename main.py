#!/usr/bin/env python3
"""Wallet horoscope for next week — make.fun bounty entry.

Writes the one-line horoscope to /output/entry.txt (no trailing newline).
Python 3.13, standard library only.
"""

from pathlib import Path

ENTRY = "Next week, your chart goes sideways, gas goes up, and your 3am self still believes tomorrow is the day."

OUTPUT_DIR = Path("/output")
OUTPUT_FILE = OUTPUT_DIR / "entry.txt"


def main() -> None:
    words = ENTRY.split()
    assert 1 <= len(ENTRY) <= 140, "entry must be 1-140 chars"
    assert len(words) <= 20, "entry must be at most 20 words"
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    OUTPUT_FILE.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
