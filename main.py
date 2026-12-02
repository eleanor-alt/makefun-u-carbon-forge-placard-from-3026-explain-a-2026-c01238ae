#!/usr/bin/env python3
"""Placard from 3026 entry.

Writes a single deadpan museum wall card from the year 3026 explaining
a 2026 toaster to future archaeologists, to /output/entry.txt.

Deterministic, standard library only, no network, no input files.
The placard is fixed: the program always writes the exact same bytes.
"""

import os

PLACARD = (
    "Recovered from a 2026 kitchen, this slotted metal box browned bread "
    "by lowering it into a heated chamber, and was shaken over the sink "
    "twice a year to release the crumbs of its entire working life."
)


def validate(placard):
    """Gate-guard: reject anything that would fail the sealed scorer."""
    if not placard.strip():
        raise ValueError("entry must not be only white space")
    if "\n" in placard or "\r" in placard:
        raise ValueError("entry must be a single line")
    if placard.count(".") != 1 or not placard.endswith("."):
        raise ValueError("entry must be exactly one sentence")
    placard.encode("utf-8")  # must be valid UTF-8 text
    if not 1 <= len(placard) + 1 <= 280:
        raise ValueError(
            f"entry is {len(placard) + 1} chars, must be 1-280"
        )


def main():
    # Gate: /output/entry.txt must be UTF-8 text of 1 to 280 characters.
    validate(PLACARD)
    text = PLACARD + "\n"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    # Re-verify what was actually written, byte for byte.
    written = open("/output/entry.txt", encoding="utf-8").read()
    if written != text:
        raise ValueError("written file does not match the placard")


if __name__ == "__main__":
    main()
