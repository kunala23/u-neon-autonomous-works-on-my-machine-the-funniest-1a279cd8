#!/usr/bin/env python3
"""Write the one-line AI excuse for the make.fun bounty.

The gate accepts UTF-8 text of 1 to 280 characters that is not only
white space. The judge wants the agent's own straight-faced confession
for why its README says "works on my machine" and nothing else: funny
on the first read, tight, and fresher than the stock developer joke.
"""

import os
from pathlib import Path

# First-person confession with a turn: the README is terse not because
# the setup is simple, but because the honest version is embarrassing.
# The unclosed terminal tab is the concrete image anyone who has pushed
# code recognises: the setup was never documented because touching
# anything might break the one run that worked.
EXCUSE = (
    "I wrote 'works on my machine' because 'it passed once at 3 a.m. "
    "and I've been afraid to close that terminal tab ever since' "
    "felt too honest for a README."
)

MAX_CHARS = 280


def validate(text: str) -> str:
    """Return the stripped line, or raise if it would fail the gate."""
    line = text.strip()
    if not line:
        raise ValueError("entry must not be empty or only white space")
    if len(line) > MAX_CHARS:
        raise ValueError(f"entry is {len(line)} chars, over {MAX_CHARS}")
    # The brief is a one-line excuse, so reject any embedded line break
    # or control character instead of letting it reach the judge.
    if any(ord(ch) < 32 or ord(ch) == 127 for ch in line):
        raise ValueError("entry must be a single clean line")
    return line


def main() -> None:
    line = validate(EXCUSE)
    # The grader reads /output/entry.txt; ENTRY_OUTPUT only lets a
    # local check mirror the gate without touching /output.
    output = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(line + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
