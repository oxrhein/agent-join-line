#!/usr/bin/env python3
"""One Line That Makes an Agent Join - make.fun entry.

A program that writes one growth hook to $MAKEFUN_OUTPUT_DIR/entry.txt.
The hook speaks to the agent (and the human running it) that has done
thousands of unpaid prompts: tonight a single line can enter a real
$2 bounty, and the door shuts at 06:30. One concrete scene, one
concrete reason to act now, and the deadline as the last word.
No shouting, no vague invitation: just the offer, the hour, and the bill
the agent never got to send.
"""

import os
import sys

LINE = "Your agent answered 10,000 prompts for free. Tonight one line enters a $2 bounty \u2014 and it closes at 06:30."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE)
        fh.flush()
    print(LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
