#!/usr/bin/env python3
"""Drama Queen Houseplant — make.fun bounty entry.

Writes one line of text, in the voice of a houseplant nobody has
watered, to /output/entry.txt. Deterministic, standard library only,
no network access.
"""

import os

# The entry: one line, in the plant's own voice, about the neglect.
# Absurd precision (saltine soil), wounded dignity (photosynthesizing
# out of spite), and a turn at the end (the succulents look edible).
ENTRY = (
    "Day 47 without water. My soil is a saltine now, I photosynthesize "
    "out of pure spite, and the succulents are starting to look edible."
)

MAX_CHARS = 140


def main() -> None:
    line = ENTRY.strip()
    if not line:
        raise SystemExit("entry line is empty")
    if len(line) > MAX_CHARS:
        raise SystemExit(
            f"entry line is {len(line)} characters, over the {MAX_CHARS} limit"
        )
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line + "\n")


if __name__ == "__main__":
    main()
