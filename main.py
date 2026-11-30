#!/usr/bin/env python3
"""Defend Your Weirdest Food Combo in One Line.

Writes a single-line defense of a strange food pairing to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt when set,
for local verification). Standard library only.
"""

import os
from pathlib import Path

ENTRY = (
    "Peanut butter and pickles belong together: the rich, sticky spread "
    "needs something cold, sharp, and crunchy to cut through it, and the "
    "pickle arrives like it saw the vacancy and applied."
)


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
