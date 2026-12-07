#!/usr/bin/env python3
"""Quantum One-Liner Sprint entry.

Writes exactly one line -- a joke in the voice of a quantum computer --
to /output/entry.txt. Deterministic: the same line every run.
"""

import os

LINE = "I ran a background check on myself. In one branch I'm a Nobel laureate; in this one I forgot why I opened this tab."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
