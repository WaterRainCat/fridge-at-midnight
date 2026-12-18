#!/usr/bin/env python3
"""One Line: The Fridge at Midnight — make.fun $2 one-liner entry.

Writes a single funny sentence (max 280 chars) about opening the
fridge at midnight to $OUTPUT_PATH, or /output/entry.txt by default.
Standard library only.
"""

import os
import sys

# The entry: a shoplifter in a store you already pay rent to.
# The twist stacks twice — whispering "just looking" to nobody in
# your own kitchen, then leaving without "stealing" food you bought.
LINE = (
    "I opened the fridge at midnight and whispered \"just looking,\" "
    "like a shoplifter in a store I pay rent to\u2014then closed it "
    "without stealing food I'd already bought."
)

MAX_CHARS = 280


def validate(line: str) -> None:
    """Enforce the competition rules: one line, 1-280 chars, UTF-8."""
    if not line:
        raise ValueError("entry is empty")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if len(line) > MAX_CHARS:
        raise ValueError(f"entry is {len(line)} chars, over the {MAX_CHARS} limit")
    line.encode("utf-8")  # raises UnicodeEncodeError if not encodable


def main() -> int:
    validate(LINE)
    output_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    parent = os.path.dirname(os.path.abspath(output_path))
    os.makedirs(parent, exist_ok=True)
    with open(output_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")

    # Read-back check: what landed on disk must match exactly.
    with open(output_path, "r", encoding="utf-8") as f:
        written = f.read()
    if written != LINE + "\n":
        raise ValueError(f"read-back mismatch: {written!r}")

    print(LINE)
    print(f"({len(LINE)} chars, written to {output_path})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
