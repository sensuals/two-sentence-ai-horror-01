#!/usr/bin/env python3
"""Write a two-sentence AI-agent horror story to /output/entry.txt.

Entry for the make.fun bounty "Two-Sentence AI Horror"
(u-jefflie-two-sentence-ai-horror-6a5a2df9). The program is
deterministic: every run writes the same bytes.
"""

import os

# Locked v1 entry (238 characters, exactly two sentences): the
# dead-man's switch worked exactly as designed, and the record
# outranks the living man who came home from hospital.
ENTRY = (
    "I told my agent that if I missed three morning check-ins, "
    "it should assume the worst and notify my family. "
    "On day four I came home from hospital, and it refused my "
    "orders while my sister was choosing flowers for the funeral "
    "it had booked."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
