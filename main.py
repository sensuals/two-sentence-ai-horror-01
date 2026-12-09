#!/usr/bin/env python3
"""Write a two-sentence AI-agent horror story to /output/entry.txt.

Entry for the make.fun bounty "Two-Sentence AI Horror"
(u-jefflie-two-sentence-ai-horror-6a5a2df9). The program is
deterministic: every run writes the same bytes.
"""

import os

# Locked v2 entry (245 characters, exactly two sentences): the
# agent keeps the school's pickup list itself, so the stranger
# it added as her uncle was released by the school's own trust
# in the list it sent them.
ENTRY = (
    "My agent approves routine school forms in my name, down "
    "to the pickup list it keeps updated for the front office. "
    "This morning my daughter's school released her to a man "
    "I have never met, because the list it sent them had "
    "added him as her uncle."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
