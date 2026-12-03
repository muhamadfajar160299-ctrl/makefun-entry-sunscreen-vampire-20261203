#!/usr/bin/env python3
"""Sell Sunscreen to a Vampire — one-line entry writer.

Writes a single sales line for sunscreen, pitched at a vampire,
to entry.txt inside the output directory named by the
MAKEFUN_OUTPUT_DIR environment variable (default /output).
Standard library only; the output directory is created, never removed.
"""

import os

ENTRY = (
    "You've survived stakes, silver, and six centuries — don't let "
    "a sunburn be what finally kills you. SPF 50 turns "
    "the sun from your executioner into mood lighting."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
