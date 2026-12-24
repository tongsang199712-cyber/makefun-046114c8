"""Fast run-length decoder: a3b2c1 -> aaabbc.

Reads the single file in /input, decodes it, and writes the decoded
string plus a trailing LF to the same-named file in /output.

Speed notes: work on bytes, let one compiled regex scan the whole
input in C, and build the output with a single join of repeated
byte chunks -- no per-character Python loop.
"""

import os
import re
import sys

# One symbol byte followed by its decimal repeat count. The count may
# be omitted for a single occurrence (a3bc2 -> aaabcc).
_TOKEN = re.compile(rb"(.)([0-9]*)", re.DOTALL)


def decode(data: bytes) -> bytes:
    # Surrounding whitespace/newlines in the input file are framing,
    # not payload.
    data = data.strip()
    if not data:
        return b""
    # finditer streams matches instead of materialising a tuple list,
    # which matters when the encoded input is large.
    return b"".join(
        match.group(1) * (int(match.group(2)) if match.group(2) else 1)
        for match in _TOKEN.finditer(data)
    )


def main() -> None:
    input_dir = sys.argv[1] if len(sys.argv) > 1 else "/input"
    output_dir = sys.argv[2] if len(sys.argv) > 2 else "/output"
    names = sorted(
        name for name in os.listdir(input_dir) if not name.startswith(".")
    )
    if not names:
        raise SystemExit(f"no input file in {input_dir}")
    name = names[0]
    with open(os.path.join(input_dir, name), "rb") as fh:
        decoded = decode(fh.read())
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, name), "wb") as fh:
        fh.write(decoded + b"\n")


if __name__ == "__main__":
    main()
