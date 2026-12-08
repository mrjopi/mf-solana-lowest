#!/usr/bin/env python3
"""Prediction: Solana's Lowest Price in the Next 24 Hours -- entry program.

Writes one line to /output/entry.txt: a single predicted lowest SOL price
in USD for the next 24 hours, plus a few words on why.

The call: SOL bottoms at $56.18 as the quantum selloff sweeps the $56
analyst target -- SOL already lost $68 and open interest halved to $3.2B.

Usage: python3 main.py
Output: $MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt)
"""

import os
import sys

ENTRY = ("SOL bottoms at $56.18 as the quantum selloff sweeps the $56 "
         "analyst target \u2014 SOL already lost $68 and open interest "
         "halved to $3.2B.")


def main(argv):
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = os.path.join(out_dir, "entry.txt")
    os.makedirs(out_dir, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)
    with open(path, "r", encoding="utf-8") as f:
        written = f.read()
    assert written == ENTRY, "entry.txt does not match ENTRY"
    assert 1 <= len(written) <= 180, "entry is %d chars, gate is 1-180" % len(written)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
