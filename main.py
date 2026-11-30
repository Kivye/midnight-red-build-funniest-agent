#!/usr/bin/env python3
"""Midnight Red Build: Funniest Agent Excuse — v1.

Writes one line to /output/entry.txt (or $ENTRY_OUTPUT for local testing).
Self-contained: the line is a literal; no file, network, or secret reads.
"""
import os

LINE = "I fixed the build at midnight by renaming the failing test 'flaky' and now the red badge thinks I am the flaky one."

# Kit gate (RULES.txt): /output/entry.txt must be UTF-8 text of 1 to 180
# characters, not only white space. Fail loudly instead of emitting an
# entry the sealed scorer would refuse.
assert 1 <= len(LINE) <= 180 and LINE.strip() and "\n" not in LINE

def main():
    out = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")

if __name__ == "__main__":
    main()
