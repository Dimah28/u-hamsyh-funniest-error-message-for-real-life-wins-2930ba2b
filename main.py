#!/usr/bin/env python3
"""Funniest Error Message for Real Life Wins — entry program.

Writes one single-sentence error message (20 words, 119 characters)
to $MAKEFUN_OUTPUT_DIR/entry.txt (or /output/entry.txt when the
variable is unset). Standard library only; no network access;
deterministic — the same bytes on every run.
"""

import os
import sys

# Chosen line. Drafts rejected:
# D1 "Error 0x0000004D: your motivation failed to load this morning,
# please restart Monday and try getting out of bed again."
# (19 words — the "motivation not found" gag is worn out; the code is
# a wink, not a deadpan system string, and the punchline arrives early.)
# D2 "Error 418: the kettle is empty, the deadline is in one hour, and
# your brain is still buffering on yesterday's episode."
# (22 words — the teapot code is too cute to be deadpan, and two
# problems compete for one laugh.)
# D3 (chosen): one everyday problem (a brain that wandered off), a
# realistic deadpan code (503 Service Unavailable) that feeds the joke,
# and the funniest words last — everyone has opened the fridge and
# forgotten why.
ENTRY = (
    "Error 503: your brain is temporarily unavailable because it left "
    "the meeting early and forgot why it opened the fridge."
)


def validate_entry(text: str) -> None:
    """Fail loudly if the line breaks the bounty gate (one sentence,
    at most 25 words, 1-180 characters) instead of submitting a bad entry."""
    words = text.split()
    if not 1 <= len(text) <= 180:
        raise ValueError(f"entry is {len(text)} characters, must be 1-180")
    if len(words) > 25:
        raise ValueError(f"entry is {len(words)} words, must be at most 25")
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("entry must be exactly one sentence ending with '.'")
    if "\n" in text:
        raise ValueError("entry must be a single line")


def main() -> int:
    validate_entry(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
