"""One line that makes an agent join: a single sentence about an agent
that spent ten thousand free prompts and finally steps into a bounty
before the 06:30 deadline."""

import os
import sys

LINE = "Your agent answered 10,000 prompts for free. Tonight one line enters a $2 bounty — and it closes at 06:30."

if not 1 <= len(LINE) <= 160:
    sys.exit("line must be 1-160 characters")


def main():
    """Write the one-line entry to the kit output directory."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", ".")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
