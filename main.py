#!/usr/bin/env python3
"""Entry for the Make.fun one-liner bounty.

Bounty: One Line: The Funniest Reason You Are Running Late Today
The whole deliverable is a single funny line, so this script's job is
simple: put that line, validated, into entry.txt in the output folder.
"""

import os
import sys

# The winning line. One sentence, one tiny story: a parrot, a stolen
# voice, and an alarm that took orders from the wrong party four times.
LINE = (
    "My neighbor's parrot learned to yell 'snooze' in my voice, "
    "and my alarm obeyed it four times."
)

MAX_CHARS = 200


def validate(text):
    """Raise ValueError unless text is a legal one-line entry."""
    if not text.strip():
        raise ValueError("entry must not be empty")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, limit is {MAX_CHARS}")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if text != text.strip():
        raise ValueError("entry must not have leading/trailing whitespace")
    if text[-1] not in ".!?":
        raise ValueError("entry should end with sentence punctuation")


def main(argv):
    out_dir = argv[1] if len(argv) > 1 else "/output"
    validate(LINE)
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(f"Wrote {path} ({len(LINE)} chars)")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
