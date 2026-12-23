#!/usr/bin/env python3
"""Write one washing-machine excuse to /output/entry.txt."""

import os

ENTRY = "I ate your left compression sock on Spin Only and keep it in my filter as a hostage for four ignored unbalanced-load beeps; the right sock has been notified."

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
