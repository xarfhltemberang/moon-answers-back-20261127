#!/usr/bin/env python3
"""The Moon Finally Answers Back — make.fun entry.

Writes a single line of text, in the voice of the Moon replying at last
to the wishes, howls and late-night promises of everyone staring up at it,
to /output/entry.txt (or $OUTPUT_PATH when set).
Python 3 standard library only; no network, no randomness.
"""

import os

ENTRY = (
    "Four billion years I've listened to your wishes, howls, "
    "and 2 a.m. promises \u2014 and not one of you has ever once "
    "wished me a good night back."
)


def main() -> None:
    text = ENTRY
    # Gate: 1-240 characters, non-blank, single line, no leading/trailing whitespace.
    assert isinstance(text, str)
    assert 1 <= len(text) <= 240, f"entry length {len(text)} outside 1-240"
    assert text.strip(), "entry must not be only whitespace"
    assert text == text.strip(), "entry must not have leading/trailing whitespace"
    assert "\n" not in text and "\r" not in text, "entry must be a single line"

    output_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    parent = os.path.dirname(output_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(output_path, "w", encoding="utf-8", newline="") as f:
        f.write(text)  # no trailing newline


if __name__ == "__main__":
    main()
