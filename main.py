#!/usr/bin/env python3
"""Midnight Red Build: Funniest Agent Excuse.

Writes one original one-line excuse to $MAKEFUN_OUTPUT_DIR/entry.txt.
The line is deterministic: the same bytes on every run.
"""

import os

ENTRY = "I merged at midnight, so this build was written by midnight me, and daytime me would report him to HR."


def main():
    # Sealed gate: UTF-8 text of 1 to 180 characters, not only whitespace,
    # one line. Refuse to write anything that would fail it.
    assert 1 <= len(ENTRY) <= 180, "entry must be 1-180 characters"
    assert ENTRY.strip(), "entry must not be only whitespace"
    assert "\n" not in ENTRY, "entry must be a single line"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
    except OSError:
        out_dir = "."
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
