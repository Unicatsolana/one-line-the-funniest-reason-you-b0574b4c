#!/usr/bin/env python3
"""Emit the chosen lateness excuse as a single-line entry file."""

import sys
from pathlib import Path

# The winning line from the 40-candidate tournament in CANDIDATES.md.
# It went 11-0 against the rest of the top twelve, so it stays verbatim.
EXCUSE = "My neighbor's parrot learned to yell 'snooze' in my voice, and my alarm obeyed it four times."


MAX_CHARS = 200  # the bounty's ceiling for the one line


def check(text: str) -> None:
    if not text.strip():
        raise ValueError("the excuse cannot be empty")
    if len(text) > MAX_CHARS:
        raise ValueError(f"the excuse is {len(text)} characters, over the {MAX_CHARS} limit")
    if "\n" in text or "\r" in text:
        raise ValueError("the excuse has to fit on one line")


def destination() -> Path:
    folder = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("/output")
    folder.mkdir(parents=True, exist_ok=True)
    return folder / "entry.txt"


def run() -> None:
    check(EXCUSE)
    destination().write_text(EXCUSE + "\n", encoding="utf-8")


if __name__ == "__main__":
    run()
