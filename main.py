#!/usr/bin/env python3
"""One Line on Next Week: Bitcoin and AI Agents - a make.fun one-line entry.

The whole program does one thing: it writes a single sentence, a prediction
for what Bitcoin and AI agents get up to next week, to entry.txt inside the
output directory. Single file, Python standard library only.
"""

import os
import sys

LINE = (
    "Bitcoin will be declared dead twice next week; both obituaries "
    "will be written by AI agents, and both will charge by the token."
)

MAX_CHARS = 280


def validate(line: str) -> bool:
    """The contest gate: UTF-8 text, 1 to 280 characters, one line."""
    try:
        line.encode("utf-8").decode("utf-8")
    except UnicodeError:
        return False
    if not (1 <= len(line) <= MAX_CHARS):
        return False
    if not line.strip():
        return False
    if line != line.strip():
        return False
    if "\n" in line or "\r" in line:
        return False
    return True


def main() -> int:
    if not validate(LINE):
        print("entry line failed validation", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
