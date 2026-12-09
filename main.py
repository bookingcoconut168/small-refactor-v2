#!/usr/bin/env python3
"""Small Refactor, 214 Files, One Line - v2 entry.

Writes one commit-message-style line to /output/entry.txt.
Deterministic, Python 3 standard library only.

The joke: a deadpan claim to have read all 214 files in a "small"
refactor, retracted in the same breath - the understatement of the
change against the scale of it, in commit-subject voice.
"""

import os

LINE = "refactor: small refactor, 214 files \u2014 read every one (I skimmed)"


def main() -> None:
    text = LINE.strip()
    # Gate self-check: UTF-8, 1-140 chars, exactly one line, not blank.
    encoded = text.encode("utf-8")
    assert 1 <= len(text) <= 140, "entry must be 1-140 characters"
    assert "\n" not in text and "\r" not in text, "entry must be a single line"
    assert text.strip(), "entry must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "wb") as f:
        f.write(encoded)


if __name__ == "__main__":
    main()
