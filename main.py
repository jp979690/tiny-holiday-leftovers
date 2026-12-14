#!/usr/bin/env python3
"""A tiny holiday honoring leftovers eaten at the open fridge.

Revised wording: solemn silence, like a critic at work.

The whole entry is the text below: one small program writes it to
/output/entry.txt, checking the 140-character gate first so
an over-long edit fails loudly here instead of silently in grading.
"""

import os

LIMIT = 140  # the competition gate, in characters
LINE = (
    "National Leftovers Day: eat yesterday's dinner standing at the fridge, in solemn silence, like a food critic judging your past self."
)


def main():
    assert 1 <= len(LINE) <= LIMIT, f"entry is {len(LINE)} chars, gate is {LIMIT}"
    assert LINE.strip(), "entry must not be only white space"
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as handle:
            handle.write(LINE + "\n")
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as handle:
            handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
