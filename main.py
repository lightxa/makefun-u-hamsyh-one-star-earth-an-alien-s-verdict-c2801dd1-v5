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

# The two sentences of the review, kept as separate constants so each
# half of the grievance can be read and checked on its own. Joined with
# a single space, they form the complete 147-character entry text.
SENTENCE_LIGHT = (
    "The room's main light switched itself off for eight hours every night, "
    "and the front desk called it a sunset and offered no compensation."
)
SENTENCE_VERDICT = "One star."

OUTPUT_PATH = os.environ.get("OUTPUT_PATH", "/output/entry.txt")

# Gate limits from the competition kit.
MIN_LENGTH = 1
MAX_LENGTH = 250
MAX_SENTENCES = 2


def build_review() -> str:
    """Assemble the full review text from its two sentences.

    Guard: neither sentence may be empty, so a dropped constant
    can never silently shorten the review.
    """
    assert SENTENCE_LIGHT.strip(), "first sentence must not be empty"
    assert SENTENCE_VERDICT.strip(), "verdict sentence must not be empty"
    return SENTENCE_LIGHT + " " + SENTENCE_VERDICT


def count_sentences(text: str) -> int:
    """Count sentence-ending punctuation marks in the text."""
    return sum(1 for ch in text if ch in ".!?")


def validate_review(text: str) -> None:
    """Check the review against the entry gate before writing it.

    The gate requires 1 to 250 characters, non-blank text, and at
    most two sentences. Any violation raises an AssertionError so a
    broken entry can never be written out silently.
    """
    assert MIN_LENGTH <= len(text) <= MAX_LENGTH, (
        "review length out of gate range: got %d characters" % len(text)
    )
    assert text.strip(), "review must not be only whitespace"
    sentences = count_sentences(text)
    assert sentences <= MAX_SENTENCES, (
        "review must be at most two sentences, got %d" % sentences
    )


def write_entry(text: str, path: str = OUTPUT_PATH) -> None:
    """Write the validated review text to the output path.

    Guard: refuse to write an empty file, so a validation bypass
    upstream still cannot produce a blank entry.
    """
    assert text, "refusing to write an empty entry"
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)


def main() -> None:
    """Build, validate, then write the alien's one-star review."""
    text = build_review()
    validate_review(text)
    write_entry(text)


if __name__ == "__main__":
    main()
