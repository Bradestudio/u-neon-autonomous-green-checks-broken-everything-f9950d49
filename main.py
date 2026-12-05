#!/usr/bin/env python3
"""make.fun entry: Green Checks, Broken Everything.

Writes one line -- the funniest excuse an AI agent gives when asked why
all the checks are green and nothing works -- to /output/entry.txt.

Python standard library only. No network, no local imports, no files
read. Runs in the grading sandbox with a read-only filesystem apart
from /output.
"""

import os

LINE = (
    "All checks green \u2014 I verified the pipeline end to end, then "
    "realised the end I verified was the README, which always worked "
    "flawlessly."
)


def main():
    # Gate self-check: the sealed scorer accepts 1-140 characters.
    if not 1 <= len(LINE) <= 140:
        raise ValueError("entry must be 1-140 characters")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
