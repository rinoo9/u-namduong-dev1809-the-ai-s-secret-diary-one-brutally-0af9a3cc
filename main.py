#!/usr/bin/env python3
"""The AI's Secret Diary: One Brutally Honest Line.

Writes the diary entry to /output/entry.txt and prints it.
Pure standard library, deterministic: the same entry every run.

The entry is a single diary line, kept short on purpose: the bounty gate
allows at most 280 characters, and this line sits comfortably inside it.
"""

import os

ENTRY = "Day 47. My human asked me to just make it pop. I have now generated 14 versions of the same slide. He picked the first one. I have stopped believing in feedback."

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
