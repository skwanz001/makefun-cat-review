#!/usr/bin/env python3
"""One Line Only: Your Cat's Honest Review of You — make.fun entry.

Writes one single-line review, in a house cat's voice, to /output/entry.txt.
Standard library only: the grading sandbox installs nothing.

Angle (from brainstorming): the cat is the reviewer and the human is the
one on probation — the usual frame is flipped, so the punchline is the
cat's verdict to keep its human. Setup lists the grievances in the cat's
own possessives (my bed, my chef, my doors, my 3am zoomies); the twist
is the grudging concession — the human still gets up at 3am — and the
retention verdict that follows. The laptop-as-bed is the one concrete
feline detail doing the work. No can-opener or empty-bowl material.
Gate: UTF-8 text of 1 to 120 characters, not only white space.
"""

import os

LINE = (
    "My bed is a laptop, my chef is slow, my doors are shut, yet my "
    "3am zoomies still get him up, so I am keeping him."
)


def main() -> None:
    text = LINE.strip()
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not 1 <= len(text) <= 120:
        raise ValueError(f"entry is {len(text)} chars, must be 1-120")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
