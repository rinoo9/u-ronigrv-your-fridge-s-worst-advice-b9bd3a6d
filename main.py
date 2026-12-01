#!/usr/bin/env python3
"""make.fun bounty entry: Your Fridge's Worst Advice.

Writes one line of terrible advice from a smart fridge to its owner
to /output/entry.txt. Deterministic: the same line every run.
"""

import os

def build_entry() -> str:
    return "Your leftovers have been in here since Tuesday, but food only goes bad if you believe in expiry dates."


def main() -> None:
    line = build_entry()
    assert 1 <= len(line) <= 200
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
