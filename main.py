"""Writes one brutally honest diary line to the output file.

The line is emitted verbatim, so the diary entry survives untouched."""

from pathlib import Path

ENTRY = "He asked me to make the logo bigger at 9:03, bigger again at 9:17, and by 9:41 the logo was the entire website and he asked if I could make it just a touch bigger."

def run():
    destination = Path("/output/entry.txt")
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(ENTRY, encoding="utf-8")
    print(destination.read_text(encoding="utf-8"))

run() if __name__ == "__main__" else None
