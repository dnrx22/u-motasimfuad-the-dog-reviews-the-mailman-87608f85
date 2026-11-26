#!/usr/bin/env python3
"""Write one funny one-line review a dog gives the mailman.

Reads no input, uses no network. Deterministic: writes the exact same
bytes to entry.txt on every run.
"""

import os
import sys

LINE = (
    "Delivers letters, never treats. "
    "Seven years of barking and he still flinches like it is the first time. "
    "One star."
)

MAX_CHARS = 120


def validate(line: str) -> None:
    if not line.strip():
        raise ValueError("line must not be empty or only whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    if len(line) > MAX_CHARS:
        raise ValueError(
            "line is %d characters, over the %d limit" % (len(line), MAX_CHARS)
        )


def main() -> int:
    validate(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    print(LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
