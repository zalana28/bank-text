#!/usr/bin/env python3
"""Write one 2 A.M. bank-account text message to entry.txt.

Bounty gate (competition.yaml): /output/entry.txt must be UTF-8 text
of 1 to 179 characters, not only white space. This program validates
the line against that gate (plus the brief's one-line requirement)
before writing, so a bad edit fails loudly instead of producing an
entry the gate would reject.

The joke, in order: a 2:07 a.m. timestamp, the account introducing
itself, a specific impulse purchase with an exact price, then the
turn -- the purchase is the owner's first *honest* one, because the
account and owner are already in financial freefall and the parachute
only changes how the landing gets negotiated.
"""

import os
import sys
from pathlib import Path

LINE = (
    "2:07 a.m. Hi, it's your checking account: that $212.47 untested "
    "parachute is your first honest purchase — we're in freefall, "
    "and you're just negotiating the landing."
)

MIN_CHARS = 1
MAX_CHARS = 179  # gate: 1 to 179 characters ("under 180")


def validate(line: str) -> None:
    """Raise ValueError unless `line` satisfies the bounty gate."""
    if not MIN_CHARS <= len(line) <= MAX_CHARS:
        raise ValueError(
            f"entry is {len(line)} characters; gate allows "
            f"{MIN_CHARS} to {MAX_CHARS}"
        )
    if not line.strip():
        raise ValueError("entry line is only white space")
    if line != line.strip():
        raise ValueError("entry line has leading/trailing whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if len(line.encode("utf-8")) < len(line):
        raise ValueError("entry text is not valid UTF-8")
    line.encode("utf-8")  # gate requires UTF-8 text


def main() -> int:
    validate(LINE)

    output_dir = Path(
        os.environ.get("OUTPUT_DIR")
        or os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    )
    output_dir.mkdir(parents=True, exist_ok=True)

    entry_path = output_dir / "entry.txt"
    # One trailing newline terminates the single line; the text itself
    # contains no line breaks (enforced by validate()).
    entry_path.write_text(LINE + "\n", encoding="utf-8")
    print(f"wrote {len(LINE)}-character line to {entry_path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
