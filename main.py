#!/usr/bin/env python3
"""Two Hours Late, One Perfect Excuse entry.

Writes one short text message: the excuse fired off to the boss
after waking up two hours late. No alarm blame, no traffic, no
cat -- a confession. The sender dreamed the whole morning routine,
shower and commute included, and woke up two hours behind the
version of themselves who made it in on time. Deterministic,
standard library only.
"""
import os
import sys

# Revised from the first draft ("I'm so sorry — ... On my way."):
# "now" adds the panic of someone already moving, and attaching
# the dash keeps the whole text inside the 25-word cap -- a
# flustered send, not a composed apology.
LINE = (
    "Morning, I'm so sorry—I dreamed I got up, showered and "
    "commuted. Real me just woke up, two hours behind dream me. "
    "On my way now."
)


def main() -> None:
    # Gate self-check: 1-180 chars, not blank, one line, 25 words max.
    assert 1 <= len(LINE) <= 180 and LINE.strip() and "\n" not in LINE
    assert len(LINE.split()) <= 25
    out = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    parent = os.path.dirname(out)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
