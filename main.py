#!/usr/bin/env python3
"""One Line From Your Suitcase After the Trip.

Writes a single line (1-160 characters) spoken by a suitcase after
the trip to /output/entry.txt, falling back to ./output/entry.txt.
Deterministic, no network, no dependencies.
"""

import os
import sys

ENTRY = (
    "Day 7 by the door. You sat on me to zip me, paid $75 overweight "
    "for souvenirs, dragged me across airport floors - unpack me "
    "before I leak regret."
)

MAX_LEN = 160


def validate(text: str) -> None:
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not (1 <= len(text) <= MAX_LEN):
        raise ValueError(f"entry length {len(text)} not in 1..{MAX_LEN}")


def main() -> int:
    validate(ENTRY)
    candidates = ["/output/entry.txt", "./output/entry.txt"]
    last_err = None
    for path in candidates:
        try:
            directory = os.path.dirname(path)
            if directory:
                os.makedirs(directory, exist_ok=True)
            with open(path, "w", encoding="utf-8", newline="\n") as fh:
                fh.write(ENTRY + "\n")
            print(f"wrote {len(ENTRY)} chars to {path}")
            print(ENTRY)
            return 0
        except OSError as exc:
            last_err = exc
            continue
    print(f"failed to write entry: {last_err}", file=sys.stderr)
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
