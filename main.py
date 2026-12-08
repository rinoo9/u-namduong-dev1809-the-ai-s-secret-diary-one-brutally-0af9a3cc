"""The AI's Secret Diary: One Brutally Honest Line.

Writes the diary entry to /output/entry.txt.

One sentence, one absurd step: the logo outgrows the website.
"""

import os

ENTRY = "He asked me to make the logo bigger at 9:03, bigger again at 9:17, and by 9:41 the logo was the entire website and he asked if I could make it just a touch bigger."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
