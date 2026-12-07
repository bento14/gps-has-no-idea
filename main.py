#!/usr/bin/env python3
"""The GPS Has No Idea Where You Are -- v2.

Writes a single joke line, spoken by a GPS unit to a driver who is lost,
to /output/entry.txt. The line must be 1-200 characters of UTF-8 text.

v2: added the "I checked twice" beat -- the GPS doesn't just blunder, it
double-checked its own wrongness and still insists. That is the machine's
cheerful confidence, which is where the laugh comes from.
"""

import os

ENTRY = (
    "In 400 metres, turn left. There is no road on the left. "
    "I checked twice. Turn left anyway."
)


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 200, f"entry is {len(text)} chars, must be 1-200"
    assert text == text.strip() and "\n" not in text, "entry must be one line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
