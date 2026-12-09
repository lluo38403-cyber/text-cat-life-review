#!/usr/bin/env python3
"""Your Cat's One-Line Review of Your Life — entry writer.

Writes the competition entry line to /output/entry.txt and prints it.
Python 3.13 standard library only; no third-party dependencies.
"""

import os

ENTRY = "You traded sleep for a glowing rectangle, call instant noodles dinner, and still expect respect — I knock things off tables with more planning than your life has."

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    """Write the entry line to the output file and echo it to stdout.

    The file is created fresh on every run, so the output is always
    exactly one line: the competition entry, nothing else.
    """
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
