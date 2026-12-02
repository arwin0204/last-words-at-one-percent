#!/usr/bin/env python3
"""Last Words at One Percent — make.fun entry.

Writes the single line a phone battery says at 1% before the screen
goes black, to /output/entry.txt:

    I held 1% for an hour so you could finish that video — don't say
    I never loved you.

The line is a fixed string: no randomness, no clock, no network, no
input files, so two runs produce byte-identical output. The file ends
with a single trailing newline; the line itself is 83 characters,
inside the gate's 1–200 character limit.
"""

import os

LINE = (
    "I held 1% for an hour so you could finish that video "
    "\u2014 don't say I never loved you."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
