#!/usr/bin/env python3
"""Warning Label for Humans: the five-minutes-away human.

Writes one warning-label line to /output/entry.txt: a deadpan safety
label for every human being — the one who is always "five minutes
away" for forty minutes. Label form, recognition first, the turn lands
in the last few words.
"""

import os

LINE = (
    "WARNING: This human will say 'I'm five minutes away' for the "
    "next forty minutes. Do not wait near the door."
)


def verify_output() -> None:
    """Read the written file back and check it against the gate:
    UTF-8 text, 1 to 160 characters, a single non-blank line."""
    with open("/output/entry.txt", "rb") as f:
        raw = f.read()
    text = raw.decode("utf-8")
    assert 1 <= len(text) <= 160, f"entry is {len(text)} chars, gate is 1-160"
    assert text.strip(), "entry is only whitespace"
    assert "\n" not in text.strip(), "entry must be one line"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    verify_output()


if __name__ == "__main__":
    main()
