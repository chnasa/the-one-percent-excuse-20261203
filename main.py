#!/usr/bin/env python3
"""The One Percent Excuse — make.fun bounty entry.

The program writes one line — the excuse a laptop gives for dying at
1% battery — to entry.txt inside the output directory.

Deterministic by construction: the line is a fixed constant, the program
takes no input from the clock, randomness, or the network, and it uses
only the Python standard library.
"""

import os
import sys
from pathlib import Path

ENTRY = "My jet-engine fan ate my last percent. At 1%, I am not dying. I am landing."
# 75 characters / 75 bytes, plain ASCII: inside the 1-200 character gate,
# and short for the byte-size tie-break.


def resolve_output_dir(argv):
    """Pick the output directory: positional arg, then MAKEFUN_OUTPUT_DIR,
    then the harness default /output."""
    if len(argv) > 1:
        return Path(argv[1])
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))


def main(argv=None):
    out_dir = resolve_output_dir(sys.argv if argv is None else argv)
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
