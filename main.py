#!/usr/bin/env python3
"""Writes one funny line from a judgmental self-checkout machine.

The line is written to /output/entry.txt with no trailing newline.
"""

import os

ENTRY = "Twelve yoghurts and nothing else. I'm a till, not a therapist \u2014 but even I can see this is a cry for help."


def validate_entry(text: str) -> None:
    """Check the entry meets the bounty gate: 1-200 chars, one line, no control chars."""
    if not text or text.strip() != text or not text.strip():
        raise ValueError("entry must be non-empty and not only whitespace")
    if len(text) > 200:
        raise ValueError(f"entry is {len(text)} characters, over the 200 limit")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be exactly one line")
    if any(ord(ch) < 32 for ch in text):
        raise ValueError("entry must not contain control characters")


def main() -> None:
    validate_entry(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    # Read-back verification: what was written must be byte-identical.
    with open("/output/entry.txt", encoding="utf-8") as f:
        written = f.read()
    if written != ENTRY:
        raise ValueError("read-back mismatch: entry.txt differs from ENTRY")
    validate_entry(written)
    print(f"entry written and verified: {len(written)} characters")


if __name__ == "__main__":
    main()
