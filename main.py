#!/usr/bin/env python3
"""One-Star Earth: An Alien's Verdict (variant 5).

Writes a two-sentence one-star review of planet Earth, filed by a
disappointed alien tourist, to /output/entry.txt.

Angle for this variant: Earth's sun and day-night cycle treated as
broken hotel lighting. The grievance is specific and traveller-logged:
the room's main light goes out for eight hours every night, and the
front desk dismisses it as a sunset and offers no compensation.
Delivery is deadpan understatement, and the review closes on a verdict
a real review site would publish.

Pure standard library, deterministic, no network at runtime.
"""

import os

REVIEW = (
    "The room's main light switched itself off for eight hours every night, "
    "and the front desk called it a sunset and offered no compensation. "
    "One star."
)

OUTPUT_PATH = os.environ.get("OUTPUT_PATH", "/output/entry.txt")


def main() -> None:
    text = REVIEW
    # Gate self-check: 1 to 250 characters, not only whitespace.
    assert 1 <= len(text) <= 250, "review length out of gate range"
    assert text.strip(), "review must not be only whitespace"
    # At most two sentences: count sentence-ending punctuation.
    terminators = sum(1 for ch in text if ch in ".!?")
    assert terminators <= 2, "review must be at most two sentences"
    parent = os.path.dirname(OUTPUT_PATH)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
