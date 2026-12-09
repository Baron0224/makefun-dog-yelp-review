#!/usr/bin/env python3
"""A dog's one-line Yelp review.

Writes a single Yelp-style review, in one dog's voice, to /output/entry.txt.
Stdlib only, deterministic: the same text is written on every run.
"""

import os

REVIEW = (
    "\u2605\u2605\u2606\u2606\u2606 The vet smelled like treats, sounded like treats, "
    "then gave me zero treats and a thermometer where treats should never go. "
    "Complaint filed."
)

OUTPUT_DIR = "/output"
OUTPUT_FILE = os.path.join(OUTPUT_DIR, "entry.txt")


def validate_review(text: str) -> None:
    """Fail loudly if the review text violates the sealed gate.

    Gate: valid UTF-8, non-whitespace, and 1-200 characters.
    """
    if not text.strip():
        raise ValueError("review text must not be empty or whitespace-only")
    if not 1 <= len(text) <= 200:
        raise ValueError(
            f"review text must be 1-200 characters, got {len(text)}"
        )
    text.encode("utf-8").decode("utf-8")  # raises on invalid UTF-8


def main() -> None:
    validate_review(REVIEW)
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    data = REVIEW.encode("utf-8")
    with open(OUTPUT_FILE, "wb") as f:
        f.write(data)
    # Only the file gets chmodded; never chmod the directory.
    os.chmod(OUTPUT_FILE, 0o644)
    with open(OUTPUT_FILE, "rb") as f:
        written = f.read()
    if written != data:
        raise SystemExit("entry.txt mismatch after write-back check")


if __name__ == "__main__":
    main()
