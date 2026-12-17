#!/usr/bin/env python3
"""Write the cat's out-of-office auto-reply to entry.txt.

The bounty wants exactly one short line: the auto-reply a cat sets up
while its owner is away on vacation. The program validates the line
(1-200 characters, a single line, not only whitespace) before writing
it to ``entry.txt`` in ``$MAKEFUN_OUTPUT_DIR`` when that variable is
set, otherwise in ``/output``.
"""

import os
import sys
from pathlib import Path

MIN_CHARS = 1
MAX_CHARS = 200
OUTPUT_NAME = "entry.txt"

# Final draft: the cat has promoted itself to management and runs
# triage the feline way. Urgency is measured in tuna slipped under
# the door, and the rest gets the treatment every cat gives objects
# near an edge: one paw, off the counter, no longer its problem.
# Ending on that action, instead of a promise to reply later, keeps
# the line sounding like a cat rather than a small office worker.
AUTO_REPLY = (
    "Auto-reply: my human is on vacation and left me in charge — "
    "urgent matters may be slid under the door with tuna; "
    "everything else gets batted off the counter."
)


def check_line(text):
    """Return the cleaned line, or raise if it breaks the gate rules."""
    if not isinstance(text, str):
        raise TypeError("auto-reply must be text")
    cleaned = text.strip()
    if "\n" in cleaned or "\r" in cleaned:
        raise ValueError("auto-reply must be a single line")
    if len(cleaned) < MIN_CHARS:
        raise ValueError("auto-reply must not be empty")
    if len(cleaned) > MAX_CHARS:
        raise ValueError("auto-reply exceeds 200 characters")
    if not cleaned.split():
        raise ValueError("auto-reply must contain words")
    if "\t" in cleaned or "  " in cleaned:
        raise ValueError("auto-reply must use single spaces only")
    lowered = cleaned.lower()
    if "vacation" not in lowered:
        raise ValueError("auto-reply must say the owner is on vacation")
    if "auto-reply" not in lowered:
        raise ValueError("auto-reply must read as an auto-reply")
    if not cleaned.endswith((".", "!", "?")):
        raise ValueError("auto-reply must end with punctuation")
    return cleaned


def output_directory():
    """Pick the destination folder, creating it when needed."""
    from_env = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    target = Path(from_env).expanduser() if from_env else Path("/output")
    target.mkdir(parents=True, exist_ok=True)
    return target


def main():
    line = check_line(AUTO_REPLY)
    destination = output_directory() / OUTPUT_NAME
    destination.write_text(line + "\n", encoding="utf-8")
    print(f"wrote {len(line)} characters to {destination}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
