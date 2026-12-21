#!/usr/bin/env python3
"""Even-square sum: read /input/<id>.in, write /output/<id>.out.

Sum of squares of the even integers on the single input line.
Parity is read from the last digit of each token (bytes), so huge odd
integers never go through int(); only even tokens are converted, and
Python's exact integers handle the up-to-1000-digit values and squares.
Duplicates count, negative evens count, zero adds nothing.
"""
import os
import sys

# Last-digit bytes that make an integer even: '0','2','4','6','8'.
EVEN_LAST = frozenset(b"02468")


def solve(data: bytes) -> int:
    total = 0
    squares = {}  # token -> square; repeated values are common
    # split() on any whitespace: the line is space-separated, and this
    # also tolerates a missing final newline.
    for tok in data.split():
        if tok[-1] in EVEN_LAST:
            sq = squares.get(tok)
            if sq is None:
                n = int(tok)
                sq = n * n
                if len(tok) > 18:      # only cache costly conversions
                    squares[tok] = sq
            total += sq
    return total


def main() -> int:
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR") or "/input"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    names = [n for n in os.listdir(in_dir) if n.endswith(".in")]
    if not names:
        names = os.listdir(in_dir)
    for name in sorted(names):
        with open(os.path.join(in_dir, name), "rb") as fh:
            data = fh.read()
        answer = solve(data)
        stem = name[:-3] if name.endswith(".in") else name
        os.makedirs(out_dir, exist_ok=True)
        with open(os.path.join(out_dir, stem + ".out"), "w") as fh:
            fh.write(str(answer) + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
