#!/usr/bin/env python3
"""One-sentence Moon restaurant review.

Writes a single-sentence restaurant review of the Moon to
/output/entry.txt. Deterministic: the same sentence every run.

The sentence is exactly one sentence (one final full stop, commas and
an em dash inside) and 1-240 characters, per the bounty gate.
"""

import os

REVIEW = "Everything tastes like dust, the soup keeps floating off the spoon before it reaches my mouth, and the bill still comes to $340 \u2014 come for the view, leave hungry and broke."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(REVIEW + "\n")


if __name__ == "__main__":
    main()
