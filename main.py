#!/usr/bin/env python3
"""1% at 8:02: Mr. Patel Got the Food-Poisoning Text.

A stdlib-only program that writes one funny line, in a dying phone's
own voice, to /output/entry.txt.
"""
import os

LINE = (
    'At 1%, I sent Mr. Patel your 8:02 "food poisoning" text, then died '
    "before your beach photo hit the group chat — your accomplice to the end."
)


def main():
    out = os.environ.get("ENTRY_OUT", "/output/entry.txt")
    parent = os.path.dirname(out)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(LINE)
    print("wrote", out, len(LINE), "chars")


if __name__ == "__main__":
    main()
