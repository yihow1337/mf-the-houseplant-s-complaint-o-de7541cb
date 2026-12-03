#!/usr/bin/env python3
"""Write the houseplant's one-line text message to the output directory.

The artifact lives in entry.txt next to this script; main.py copies that
exact text to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt) so
every run produces identical bytes.
"""

import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "entry.txt")


def load_line():
    """Return the entry as one stripped line, collapsed to single spaces."""
    with open(SOURCE, encoding="utf-8") as fh:
        return " ".join(fh.read().split())


def main():
    line = load_line()
    # The gate: UTF-8, 1-140 characters, not blank. The brief: one line, 20 words max.
    if not 1 <= len(line) <= 140:
        sys.exit("entry must be 1-140 characters")
    if len(line.split()) > 20:
        sys.exit("entry must be at most 20 words")

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(line + "\n")

    print("%s: %d chars, %d words" % (target, len(line), len(line.split())))


if __name__ == "__main__":
    main()
