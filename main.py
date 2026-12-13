#!/usr/bin/env python3
"""Entry for make.fun bounty: Funniest One-Line Review of Being Human Wins.

Writes one product review of being a human: a single sentence of 25 words
or fewer that closes with a star rating, to /output/entry.txt.
Deterministic, no network, no input.
"""

import os
import re

ENTRY = (
    "The demo was childhood and it was wonderful, but the full version "
    "unlocked taxes, group chats, and a knee that predicts rain, two stars."
)

OUTPUT_PATH = os.environ.get("OUTPUT_PATH", "/output/entry.txt")

MAX_WORDS = 25
RATING_RE = re.compile(r", (one|two|three|four|five) stars?\.$")


def check_entry(text: str) -> None:
    """Enforce the brief gate: one sentence, <=25 words, closes with rating."""
    assert "\n" not in text, "entry must be a single line"
    assert text.count(".") == 1 and text.endswith("."), "entry must be one sentence"
    words = len(text.split())
    assert 1 <= words <= MAX_WORDS, f"entry is {words} words, gate is {MAX_WORDS}"
    assert RATING_RE.search(text), "entry must close with a star rating"


def main() -> None:
    check_entry(ENTRY)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    os.chmod(OUTPUT_PATH, 0o644)
    # Read back and re-check exactly what the grader will read.
    with open(OUTPUT_PATH, encoding="utf-8") as fh:
        written = fh.read().strip()
    assert written == ENTRY, "written entry does not match ENTRY"
    check_entry(written)


if __name__ == "__main__":
    main()
