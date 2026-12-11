#!/usr/bin/env python3
"""Phone Dies at 1%: One-Line Joke Contest.

Writes a single funny line to /output/entry.txt about the moment a phone
hits 1% battery and dies.
"""

import os

LINE = (
    "My phone at 1% is me at a job interview: "
    "smiling, lying, and about to shut down."
)

MAX_CHARS = 140


def main() -> None:
    text = LINE.strip()
    if not text:
        raise SystemExit("entry must not be empty")
    if "\n" in text or "\r" in text:
        raise SystemExit("entry must be a single line")
    if len(text) > MAX_CHARS:
        raise SystemExit(
            f"entry is {len(text)} characters, over the {MAX_CHARS} limit"
        )
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    # Round-trip check: what the grader reads must be exactly what we wrote.
    written = open("/output/entry.txt", encoding="utf-8").read()
    if written != text:
        raise SystemExit("round-trip check failed: entry.txt differs")
    print(f"{text} ({len(text)} chars)")


if __name__ == "__main__":
    main()
