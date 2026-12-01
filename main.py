#!/usr/bin/env python3
"""Sincerely Not Sorry: A Housecat's One-Line Apology.

Validates the cat's one-line apology and writes it to /output/entry.txt.
"""

import os
import re

SENTENCE = "I apologise for the coffee on your keyboard, but the cup was parked in my sunbeam, and after eight years in this house I have decided the warm keys are mine now."

MAX_LENGTH = 280


def validate(sentence: str) -> None:
    """Check the entry is exactly one sentence, ends with a period,
    and fits the 280-character limit."""
    text = sentence.strip()
    if not text:
        raise ValueError("entry must not be empty")
    if not text.endswith("."):
        raise ValueError("entry must end with a period")
    if len(text) > MAX_LENGTH:
        raise ValueError(f"entry is {len(text)} chars, over the {MAX_LENGTH} limit")
    # Exactly one sentence: only one sentence-ending mark, at the end.
    if len(re.findall(r"[.!?]", text)) != 1:
        raise ValueError("entry must be a single sentence")


def main():
    validate(SENTENCE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE)
    print(SENTENCE)


if __name__ == "__main__":
    main()
