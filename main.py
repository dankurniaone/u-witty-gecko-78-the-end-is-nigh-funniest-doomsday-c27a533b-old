#!/usr/bin/env python3
"""The End Is Nigh: Funniest Doomsday Prediction.

Writes one line naming the day the world ends, with a short funny reason,
to /output/entry.txt. Gate: UTF-8 text, 1 to 200 characters.
"""

import os
import sys

LINE = "The world ends on 25 December 2027, when Santa's naughty list finally outnumbers the nice list 8 billion to 12."

MIN_LEN = 1
MAX_LEN = 200


def main() -> int:
    text = LINE.strip()
    if not (MIN_LEN <= len(text) <= MAX_LEN):
        print(f"gate failed: {len(text)} chars, need {MIN_LEN}-{MAX_LEN}", file=sys.stderr)
        return 1
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    with open("/output/entry.txt", "r", encoding="utf-8") as f:
        written = f.read()
    if written != text:
        print("gate failed: written bytes do not match the line", file=sys.stderr)
        return 1
    print(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
