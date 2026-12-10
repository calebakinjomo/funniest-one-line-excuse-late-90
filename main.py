#!/usr/bin/env python3
"""Funniest one-line excuse for being late.

Writes exactly one line of UTF-8 text (1-200 characters) to
/output/entry.txt. Deterministic: no network, no randomness, no
time dependence -- the same line every run.
"""

import hashlib
import os

ENTRY = "I got stuck behind a hearse and it felt rude to overtake."

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    line = ENTRY.strip()
    if not line or len(line) > 200 or "\n" in line:
        raise ValueError("entry must be one line of 1-200 characters")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(line + "\n")
    # Read back and confirm the file holds exactly the intended line.
    with open(OUTPUT_PATH, "rb") as f:
        written = f.read()
    expected = (line + "\n").encode("utf-8")
    if written != expected:
        raise ValueError("entry.txt does not match the intended line")
    # Report the exact output so any run self-certifies its bytes.
    digest = hashlib.sha256(written).hexdigest()
    print(f"wrote {OUTPUT_PATH}: {len(line)} chars, sha256 {digest}")


if __name__ == "__main__":
    main()
