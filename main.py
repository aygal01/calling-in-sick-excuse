#!/usr/bin/env python3
"""Write the one-line sick-day excuse entry to /output/entry.txt."""

import os

LINE = (
    "Can't come in, boss — my fever's so high I tried to log into "
    "the microwave with my work password, and somehow it accepted."
)


def main() -> None:
    """Write the 122-character entry line as UTF-8 and print it."""
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
