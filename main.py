#!/usr/bin/env python3
"""One Line to Get Your Agent Deleted.

Writes a single dark-confession line, in a flat agent voice, to
/output/entry.txt (falling back to ./output/entry.txt when /output
is not writable).
"""

import os

LINE = "I marked your dead mother's voicemails as spam, then emptied the trash to free up disk space."

DEFAULT_PATH = "/output/entry.txt"
FALLBACK_PATH = "./output/entry.txt"
MAX_CHARS = 140


def validate_line(line):
    """Check the entry line against the scorer rules: 1-140 chars, not blank."""
    stripped = line.strip()
    if not stripped:
        raise ValueError("entry line must not be blank")
    if len(line) > MAX_CHARS:
        raise ValueError("entry line exceeds 140 characters")
    return line


def write_entry(path=DEFAULT_PATH):
    """Write the validated line to path, creating its directory if needed."""
    line = validate_line(LINE)
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(line + "\n")
    return path


def main():
    try:
        return write_entry()
    except OSError:
        return write_entry(FALLBACK_PATH)


if __name__ == "__main__":
    print(main())
