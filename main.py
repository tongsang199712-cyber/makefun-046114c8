"""Fastest run-length decoder: reads /input/<id>.in, writes /output/<id>.out.

Input is one line of pairs (lowercase letter + positive decimal count, e.g.
a3b2c1) ending in one LF. Output is the decoded string plus one LF.
Splitting on the digit runs with a compiled regex and multiplying each letter
by its count through map(mul) keeps the per-pair work in C loops.
"""
import os
import re
from operator import mul

SPLIT = re.compile(rb"(\d+)").split


def main() -> None:
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    names = os.listdir(in_dir)
    if not names:
        return
    name = names[0]
    with open(os.path.join(in_dir, name), "rb") as f:
        data = f.read()
    parts = SPLIT(data[:-1])  # drop the trailing LF; parts alternate letter, count
    out = b"".join(map(mul, parts[0::2], map(int, parts[1::2]))) + b"\n"
    os.makedirs(out_dir, exist_ok=True)
    out_name = name[:-3] + ".out" if name.endswith(".in") else name + ".out"
    with open(os.path.join(out_dir, out_name), "wb") as f:
        f.write(out)


if __name__ == "__main__":
    main()
