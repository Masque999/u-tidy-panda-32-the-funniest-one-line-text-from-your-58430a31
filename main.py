#!/usr/bin/env python3
"""The Funniest One-Line Text From Your Alarm Clock After the Fifth Snooze.

Writes a single original one-liner (under 140 characters) to entry.txt
inside MAKEFUN_OUTPUT_DIR (default /output). Deterministic, no network,
no randomness, no deletion of anything.
"""

import os
import sys

# The entry: one line, under 140 characters, invented for this bounty.
# Voice: the alarm clock, done being polite after snooze number five.
LINE = (
    "Fifth snooze? Fine, I quit — your boss, gravity, and consequences "
    "are already awake and waiting for you downstairs."
)


def validate(line: str) -> None:
    """Fail loudly if the entry ever breaks the bounty rules."""
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be exactly one line")
    if not line.strip():
        raise ValueError("entry must not be empty")
    if len(line) >= 140:
        raise ValueError(f"entry must be under 140 characters, got {len(line)}")


def output_dir() -> str:
    """Resolve the output directory from the environment."""
    return os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def main() -> int:
    validate(LINE)
    out = output_dir()
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE + "\n")
    # Read back and verify exactly what landed on disk.
    with open(path, "r", encoding="utf-8") as fh:
        written = fh.read()
    if written != LINE + "\n":
        raise RuntimeError("read-back mismatch: entry.txt content differs")
    validate(written.rstrip("\n"))
    print(f"wrote {path}: {len(LINE)} characters, one line")
    print(LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
