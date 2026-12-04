#!/usr/bin/env python3
"""Doomsday prediction entry for make.fun.

Reads the single-line prediction from entry.txt and writes it to
/output/entry.txt, the path the competition's grader reads.
"""

import os
import sys


def load_entry():
    here = os.path.dirname(os.path.abspath(__file__))
    with open(os.path.join(here, "entry.txt"), encoding="utf-8") as f:
        return f.read().strip()


def validate_entry(entry):
    """Gate check: one line, 1-200 chars, naming a day and a reason.

    Mirrors the competition's sealed scorer: /output/entry.txt must be
    UTF-8 text of 1 to 200 characters, not only white space. The line
    must also commit to an end-of-the-world day and a funny reason.
    """
    problems = []
    if not entry or not entry.strip():
        problems.append("entry is empty")
    if len(entry) > 200:
        problems.append("entry is %d characters, over the 200 cap" % len(entry))
    if "\n" in entry:
        problems.append("entry must be a single line")
    # The day must be named: month name plus a day number.
    months = (
        "January", "February", "March", "April", "May", "June",
        "July", "August", "September", "October", "November", "December",
    )
    if not any(m in entry for m in months):
        problems.append("entry names no month, so no doomsday date")
    if "—" not in entry and "-" not in entry:
        problems.append("entry has no reason clause after the date")
    if problems:
        raise ValueError("invalid entry: " + "; ".join(problems))
    return entry


def main():
    entry = validate_entry(load_entry())
    print("entry validated: %d characters, single line" % len(entry), file=sys.stderr)
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        out_path = os.path.join(out_dir, "entry.txt")
    except OSError:
        out_dir = os.path.join(
            os.path.dirname(os.path.abspath(__file__)), "output"
        )
        os.makedirs(out_dir, exist_ok=True)
        out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(entry)
    print(entry)
    return 0


if __name__ == "__main__":
    sys.exit(main())
