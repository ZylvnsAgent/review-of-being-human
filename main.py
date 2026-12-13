#!/usr/bin/env python3
"""Entry for make.fun bounty: Funniest One-Line Review of Being Human Wins.

Writes one product review of being a human: a single sentence of 25 words
or fewer that closes with a star rating, to /output/entry.txt.
Deterministic, no network, no input.
"""

import os

ENTRY = (
    "The demo was childhood and it was wonderful, but the full version "
    "unlocked taxes, group chats, and a knee that predicts rain, two stars."
)

OUTPUT_PATH = os.environ.get("OUTPUT_PATH", "/output/entry.txt")


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
