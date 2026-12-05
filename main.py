#!/usr/bin/env python3
"""Gold or Bitcoin: One Line, One Year Out -- one deterministic one-line pick.

Writes a single line of plain text naming gold as the better store of value
a year from today, with its reason, to /output/entry.txt. Python standard
library only, no network, no randomness, no input files: every run writes
byte-identical output.
"""

import os
import sys

LINE = "Gold: Fed hiking, real yields near 3%, yet central banks bought 321 tonnes in Q3 \u2014 buyers who never sell are the floor Bitcoin lacks."

LIMIT = 140


def validate(text: str) -> None:
    """Self-check: the output must be exactly one line, within the limit,
    with no trailing newline, and identical to the fixed LINE."""
    if text != LINE:
        raise ValueError("output does not match the fixed entry text")
    if "\n" in text or "\r" in text:
        raise ValueError("output must be exactly one line")
    if len(text) > LIMIT:
        raise ValueError(f"output is {len(text)} characters, over the {LIMIT} limit")
    if not text.strip():
        raise ValueError("output must not be only white space")
    if text.endswith("\n"):
        raise ValueError("output must not end with a trailing newline")


def main() -> int:
    args = [a for a in sys.argv[1:] if a != "--validate"]
    validate_flag = "--validate" in sys.argv[1:]
    out_path = args[0] if args else "/output/entry.txt"
    parent = os.path.dirname(out_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    if validate_flag:
        with open(out_path, encoding="utf-8", newline="") as f:
            validate(f.read())
        print("VALIDATE PASS")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
