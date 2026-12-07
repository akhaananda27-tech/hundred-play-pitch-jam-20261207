#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Write the four-line pitch to MAKEFUN_OUTPUT_DIR/entry.txt, byte for byte."""
import os
from pathlib import Path

HERE = Path(__file__).resolve().parent


def main():
    text = (HERE / "entry.txt").read_text(encoding="utf-8")
    out_dir = Path(os.environ["MAKEFUN_OUTPUT_DIR"])
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
