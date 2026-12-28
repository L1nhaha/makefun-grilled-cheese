#!/usr/bin/env python3
"""Write the one-line grilled cheese recipe to /output/entry.txt."""

import os

RECIPE = (
    "Mayo edge-to-edge on thick sourdough, sharp cheddar plus gruyère and "
    "a whisper of mustard inside, low in a dry pan 3 minutes a side under "
    "a lid, then rest 60 seconds so the cheese sets in ribbons."
)


def main() -> None:
    assert 1 <= len(RECIPE) <= 200, len(RECIPE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(RECIPE + "\n")


if __name__ == "__main__":
    main()
