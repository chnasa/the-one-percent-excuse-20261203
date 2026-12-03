#!/usr/bin/env python3
"""The One Percent Excuse — make.fun bounty entry.

Writes the laptop's excuse for dying at 1% battery to /output/entry.txt.
Deterministic: the same fixed text on every run, stdlib only.
"""

import os
import sys
from pathlib import Path

LINE = "My fan sounded like a jet engine all afternoon. At 1%, I am not dying. I am landing."
# 84 chars / 84 bytes ASCII — inside the 1-200 char gate, and short for the
# byte-size tie-break.


def main() -> None:
    # Optional positional output dir wins over the env var; env var wins over
    # the /output default. Usage: python3 main.py [output_dir]
    if len(sys.argv) > 1:
        out_dir = Path(sys.argv[1])
    else:
        out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
