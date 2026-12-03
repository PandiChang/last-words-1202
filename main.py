#!/usr/bin/env python3
"""Last Words at One Percent - make.fun one-line entry.

The whole entry is a single line in entry.txt: what a phone battery
would say with 1% left. This script checks the line against the gate
(one line, 1-140 characters, not blank), writes it to
/output/entry.txt for the judges, reads the file back to make sure
what landed on disk is exactly what passed the check, and prints it.

Python 3 standard library only, no network.
"""

import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ENTRY_PATH = os.path.join(HERE, "entry.txt")
MIN_CHARS = 1
MAX_CHARS = 140


def read_entry() -> str:
    with open(ENTRY_PATH, "r", encoding="utf-8") as f:
        return f.read().strip()


def validate(text: str):
    """Return an error message, or None when the entry passes.

    The 140 cap is the competition's verified gate for this round;
    an earlier draft of this script allowed 200, which would have
    let an over-long line through to a rejection.
    """
    if not text:
        return "entry is empty"
    if "\n" in text or "\r" in text:
        return "entry must be a single line"
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        return "entry is %d chars, gate is %d-%d" % (len(text), MIN_CHARS, MAX_CHARS)
    return None


def write_output(text: str) -> str:
    """Write the entry where the judges look for it; return the path."""
    path = "/output/entry.txt"
    try:
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "w", encoding="utf-8") as f:
            f.write(text)
    except OSError:
        # /output is not writable here (a local dry run, most likely):
        # keep the artifact next to this script instead of failing.
        path = os.path.join(HERE, "output", "entry.txt")
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "w", encoding="utf-8") as f:
            f.write(text)
        print("note: /output unavailable, wrote %s" % path, file=sys.stderr)
    return path


def main() -> int:
    text = read_entry()

    problem = validate(text)
    if problem is not None:
        print(problem, file=sys.stderr)
        return 1

    path = write_output(text)

    # Read it back: a stray newline or an encoding slip has to fail
    # here, not in front of the judges.
    with open(path, "r", encoding="utf-8") as f:
        written = f.read()
    if written != text:
        print("round-trip mismatch: wrote %d chars, read back %d"
              % (len(text), len(written)), file=sys.stderr)
        return 1

    print("%s (%d chars)" % (text, len(text)))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
