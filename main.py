#!/usr/bin/env python3
"""Sincerely Not Sorry: A Housecat's One-Line Apology.

Writes the cat's one-line apology to /output/entry.txt.
"""

import os

SENTENCE = "I apologise for the coffee on your keyboard, but the cup was parked in my sunbeam, and after eight years in this house I have decided the warm keys are mine now."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
