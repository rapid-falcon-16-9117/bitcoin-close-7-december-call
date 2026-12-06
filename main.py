#!/usr/bin/env python3
"""Bitcoin closing-price call for 7 December 2026.

Writes exactly one exact price plus one sentence of reasoning to
``entry.txt`` inside the output directory. Standard library only.

The call: an oversold snap-back. The 14-day RSI printed 12.6 after the
5 December crash to $40,833, its lowest since November 2018, so buyers
reclaim the 5 December open of $45,500 and clear $46,000.
"""

import os
import sys

CALL = (
    "$46,417 \u2014 the 14-day RSI at 12.6, its lowest since November 2018, "
    "drives a snap-back that reclaims the 5 December open of $45,500 and "
    "clears $46,000."
)


def output_dir():
    """Resolve the output directory, honouring the harness variable."""
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"


def check_call(text):
    """Gate check: the entry must be 1-240 characters of non-blank text."""
    if not 1 <= len(text) <= 240:
        raise ValueError(
            "entry must be 1-240 characters, got %d" % len(text)
        )
    if not text.strip():
        raise ValueError("entry must not be only white space")
    return text


def main():
    target_dir = output_dir()
    os.makedirs(target_dir, exist_ok=True)
    target = os.path.join(target_dir, "entry.txt")
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(check_call(CALL))
    return 0


if __name__ == "__main__":
    sys.exit(main())
