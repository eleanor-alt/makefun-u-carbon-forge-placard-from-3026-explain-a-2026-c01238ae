#!/usr/bin/env python3
"""Placard from 3026: The Toaster.

Writes one deadpan museum wall card — a single sentence explaining a
2026 household toaster to future archaeologists — to /output/entry.txt.

Deterministic and standard-library only: the text is fixed in this file,
so every run produces byte-identical output.
"""

import os
import sys

ENTRY = (
    "Recovered from a 2026 kitchen, this slotted metal box browned bread "
    "by lowering it into a heated chamber, and was shaken over the sink "
    "twice a year to release the crumbs of its entire working life."
)

MIN_CHARS = 1
MAX_CHARS = 280


def main() -> int:
    text = ENTRY

    # Gate: UTF-8 text of 1 to 280 characters, not only white space.
    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        print(
            f"entry is {len(text)} characters, outside the "
            f"{MIN_CHARS}-{MAX_CHARS} range",
            file=sys.stderr,
        )
        return 1
    if not text.strip():
        print("entry is only white space", file=sys.stderr)
        return 1

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")

    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)

    # Read-back verification: the file must hold exactly the entry text.
    with open(path, "rb") as f:
        written = f.read()
    if written != text.encode("utf-8"):
        print("read-back verification failed: entry.txt differs", file=sys.stderr)
        return 1

    print(f"wrote {len(text)} characters to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
