#!/usr/bin/env python3
"""Write one funny defense of a weird food combo to /output/entry.txt.

Entry for the make.fun bounty "Defend Your Weirdest Food Combo in One Line":
a single line (1-199 characters) arguing why the pairing works, on flavor
logic, texture and temperature - not just naming the foods.
"""

import os

# The defense: Hot Cheetos on vanilla ice cream. The cold cream cools the
# heat, the crunch saves the melt, and the chili-salt makes the vanilla
# taste spicy on purpose.
ENTRY = (
    "Hot Cheetos on vanilla ice cream isn't a dare, it's engineering: "
    "cold cream tames the heat, crunch saves the melt, and the chili-salt "
    "makes vanilla taste like it meant to be spicy."
)

OUTPUT_PATH = "/output/entry.txt"

# Gate: 1 to 199 characters, exactly one line, UTF-8 text.
MIN_CHARS = 1
MAX_CHARS = 199


def validate(entry):
    """Validate the entry line before writing it."""
    if not entry or not entry.strip():
        raise ValueError("entry must not be empty or only whitespace")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be exactly one line")
    if not MIN_CHARS <= len(entry) <= MAX_CHARS:
        raise ValueError(
            f"entry is {len(entry)} chars, outside the "
            f"{MIN_CHARS}-{MAX_CHARS} range"
        )
    entry.encode("utf-8")  # must be plain UTF-8 text
    return entry


def main():
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    # Write the line exactly, with no trailing newline, so the file's
    # character count is the line's character count.
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(validate(ENTRY))


if __name__ == "__main__":
    main()
