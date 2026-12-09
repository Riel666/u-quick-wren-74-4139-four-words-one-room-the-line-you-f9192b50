#!/usr/bin/env python3
"""Write one line for "Four Words, One Room: The Line You Said Out Loud" to /output/entry.txt.

The line is "Do We Clap Now?": one context sentence plus the line actually said out loud in a room and immediately regretted: after the boss's layoff speech, the speaker asks whether to clap — then corrects himself mid-sentence. 92 characters,
inside the competition gate of 1-140 characters, plain UTF-8 text, no
trailing newline. Python 3, standard library only, no network.
"""

import os

ENTRY = """My boss had just finished the layoff speech. “So… do we clap now, or is that in poor taste?”"""

# The entry line, byte for byte: no trailing newline, nothing added or cut.


def main():
    assert 1 <= len(ENTRY) <= 140, len(ENTRY)
    assert ENTRY == ENTRY.strip()

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
