#!/usr/bin/env python3
"""Your Fridge Writes Your Dating Profile — make.fun one-line entry.

The program writes exactly one line to /output/entry.txt: the dating
profile a fridge would write about its owner, based on what is inside it.
"""

import os

LINE = (
    "His fridge wrote this: he buys kale with sincere intentions, eats "
    "takeout over the sink at 1 a.m., and whispers 'still good' at "
    "yogurt older than most marriages. He needs warmth; I run at 38°F."
)


def main() -> None:
    text = LINE.strip()
    assert 1 <= len(text) <= 200, len(text)
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(text + "\n")
    except OSError:
        # Read-only mount fallback: keep a local copy beside the program.
        here = os.path.dirname(os.path.abspath(__file__))
        with open(os.path.join(here, "entry.txt"), "w", encoding="utf-8") as fh:
            fh.write(text + "\n")
    print(text)


if __name__ == "__main__":
    main()
