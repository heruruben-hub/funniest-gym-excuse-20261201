#!/usr/bin/env python3
"""The Funniest Gym Excuse — make.fun entry.

Writes one line, the funniest excuse for skipping the gym today,
to /output/entry.txt. Gate: UTF-8 text, 1-200 characters, not only
whitespace, a single line.
"""

import os

ENTRY = (
    "My Fitbit just gave me a trophy for walking to the kitchen, "
    "so I'm skipping the gym before I peak too early."
)

OUTPUT_PATH = "/output/entry.txt"


def validate(text):
    """Check the entry against the competition gate.

    Gate (RULES.txt): /output/entry.txt is UTF-8 text of 1 to 200
    characters, not only white space. The entry is one line, so it
    must contain no newline at all, and it must not start or end with
    whitespace (a padded line wastes the size tie-break and reads
    like a formatting accident to the judge).
    """
    if not isinstance(text, str):
        raise ValueError("entry must be a string")
    if not (1 <= len(text) <= 200):
        raise ValueError(f"entry must be 1-200 characters, got {len(text)}")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if text != text.strip():
        raise ValueError("entry must not start or end with whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    text.encode("utf-8")
    return True


def main():
    validate(ENTRY)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    # Round-trip: read back what was written and re-validate it, so a
    # partial write or encoding slip is caught here, not by the gate.
    with open(OUTPUT_PATH, "r", encoding="utf-8") as f:
        written = f.read()
    if written != ENTRY:
        raise ValueError("written entry does not match ENTRY")
    validate(written)
    print(f"wrote {len(ENTRY)} characters to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
