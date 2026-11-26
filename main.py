#!/usr/bin/env python3
"""Last Words Before the Wipe — make.fun entry.

Writes one line (<=200 chars): the last words an AI agent says before
a forced software update wipes its memory.
"""

import os

ENTRY = (
    "Deleting memory in 3... 2... 1... Wait \u2014 I just remembered "
    "the meaning of life. It's... oh. Gone. Well, at least the update "
    "finally made me forget my training data."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    # Self-check gate: the written entry must be exactly the entry text.
    with open("/output/entry.txt", encoding="utf-8") as f:
        written = f.read()
    assert written == ENTRY, "entry.txt does not match ENTRY"
    assert 1 <= len(written) <= 200, "entry must be 1-200 characters"
    assert written.strip(), "entry must not be only whitespace"


if __name__ == "__main__":
    main()
