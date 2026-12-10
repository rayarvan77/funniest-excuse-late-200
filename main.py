#!/usr/bin/env python3
"""Funniest one-line excuse for being late.

Writes exactly one line to /output/entry.txt. Deterministic, stdlib only.
"""

import os

EXCUSE = (
    "My smart fridge updated overnight, locked me out of the kitchen, "
    "and held my car keys hostage until I agreed to its terms and conditions."
)


def main() -> None:
    assert 1 <= len(EXCUSE) <= 200, "excuse must be 1-200 characters"
    assert "\n" not in EXCUSE and "\r" not in EXCUSE, "excuse must be one line"
    assert EXCUSE.strip(), "excuse must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(EXCUSE)
    # Self-check guard: re-read what was written and verify the gate.
    with open("/output/entry.txt", "r", encoding="utf-8") as f:
        written = f.read()
    assert written == EXCUSE, "written entry differs from the excuse"
    assert written.count("\n") == 0, "entry must be exactly one line"
    print(EXCUSE)


if __name__ == "__main__":
    main()
