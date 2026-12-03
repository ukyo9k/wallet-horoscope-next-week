#!/usr/bin/env python3
"""Wallet Horoscopes for Next Week — make.fun bounty entry.

Writes one line, at most 20 words: next week's horoscope for a crypto
wallet, as judged by a tired degen. The line is fixed in this file; the
program just writes it to /output/entry.txt (no trailing newline, so the
file holds exactly the line the judge reads).
"""

ENTRY = (
    "Next week, your chart goes sideways, gas goes up, "
    "and your 3am self still believes tomorrow is the day."
)


def main() -> None:
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
