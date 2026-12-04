#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Write the competition artifact: one short explanation of make.fun for a grandma.

The explanation lives in entry.txt beside this file, the single place it is
edited. This program copies it to the output directory as entry.txt with no
trailing newline, so every run writes the same bytes.
"""

import os
import sys
from pathlib import Path

SOURCE = Path(__file__).resolve().parent / "entry.txt"
MAX_CHARS = 280


def read_entry() -> str:
    """The explanation, stripped of the editor's trailing newline."""
    return SOURCE.read_text(encoding="utf-8").strip()


def main() -> int:
    text = read_entry()

    # The same conditions the sealed gate checks: UTF-8, 1..280 characters,
    # not only white space.
    if not text or len(text) > MAX_CHARS:
        print(f"entry.txt fails the gate at {len(text)} chars", file=sys.stderr)
        return 1

    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_bytes(text.encode("utf-8"))

    print(f"wrote {len(text)} chars to {out_dir / 'entry.txt'}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
