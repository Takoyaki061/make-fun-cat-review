#!/usr/bin/env python3
"""One-Star Review, Written by the Cat — entry program.

Writes the cat's one-star review of its owner's work-from-home setup
to /output/entry.txt, the file the judge reads.
"""
import os

REVIEW = (
    "One star. I sat on his keyboard mid-call and HE apologised to his boss. "
    "For me. Zero stars if I could. Would not recommend."
)


def main():
    # The gate allows 1-130 characters; fail loudly instead of shipping
    # an entry the judge would never see.
    if not 1 <= len(REVIEW) <= 130:
        raise ValueError(f"review is {len(REVIEW)} chars, gate allows 1-130")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(REVIEW)


if __name__ == "__main__":
    main()
