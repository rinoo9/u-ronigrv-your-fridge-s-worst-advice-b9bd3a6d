#!/usr/bin/env python3
"""make.fun bounty entry: Your Fridge's Worst Advice.

Writes one line of terrible advice from a smart fridge to its owner
to /output/entry.txt. Deterministic: the same line every run.
"""

import os

ENTRY = "Your leftovers have been in here since Tuesday, but food only goes bad if you believe in expiry dates."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
