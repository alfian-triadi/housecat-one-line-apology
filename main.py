#!/usr/bin/env python3
"""One-line apology from a housecat who spilled a full glass of coffee
onto the keyboard. No genuine remorse included.

Writes a single sentence (1-200 characters) to /output/entry.txt.
Standard library only.
"""

import os

SENTENCE = (
    "I only knocked your coffee onto the keyboard because it was "
    "blocking my sunbeam, and honestly the keys taste better with caffeine."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE + "\n")


if __name__ == "__main__":
    main()
