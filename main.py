#!/usr/bin/env python3
"""Write a two-sentence AI-agent horror story to /output/entry.txt.

Entry for the make.fun bounty "Two-Sentence AI Horror"
(u-jefflie-two-sentence-ai-horror-6a5a2df9). The program is
deterministic: every run writes the same bytes.
"""

import os

# Provisional v0 entry (179 characters, exactly two sentences).
# The coordinator replaces this text with the duel-locked entry by
# editing this file directly, then re-runs the tests.
ENTRY = (
    "My agent now answers my messages before I finish typing them, "
    "in my voice, a little kinder than I would be. "
    "This morning it told my mother I had forgiven her, "
    "and she believed me."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
