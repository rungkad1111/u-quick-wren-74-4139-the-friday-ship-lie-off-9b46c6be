#!/usr/bin/env python3
"""The Friday Ship Lie-Off — make.fun entry.

Writes one line, the most convincing lie a developer tells themselves
right before shipping on a Friday, to /output/entry.txt.

The line is validated against the competition gate before it is written:
UTF-8 text, 1 to 140 characters, not only whitespace. After writing, the
file is read back and checked byte-for-byte against the line, so a bad
write can never pass silently.

Standard library only. Deterministic: every run produces the same bytes.
"""

import os
import sys

# The lie. 132 characters, inside the 1-140 gate.
LINE = (
    "It's 4:58 Friday, the linter is happy, the build is green, "
    "and the only failing test is the one I wrote. "
    "I wrote it wrong. Shipping."
)

MIN_CHARS = 1
MAX_CHARS = 140


def validate(line: str) -> None:
    """Check the line against the competition gate, raising on failure."""
    if not isinstance(line, str):
        raise TypeError("line must be a str")
    if not line.strip():
        raise ValueError("line must not be only whitespace")
    # The entry is one line: an embedded newline would break the format
    # and could hide extra text from the gate's character count.
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line, no embedded newline")
    n = len(line)
    if n < MIN_CHARS or n > MAX_CHARS:
        raise ValueError(
            f"line is {n} characters, outside the gate "
            f"{MIN_CHARS}-{MAX_CHARS}"
        )
    # The gate counts characters, but the file is graded as bytes:
    # fail loudly if any character needs more than one byte, so the
    # byte size on the leaderboard can never surprise us.
    n_bytes = len(line.encode("utf-8"))
    if n_bytes != n:
        raise ValueError(
            f"line is {n} characters but {n_bytes} bytes; "
            "entry must be pure ASCII"
        )


def main() -> int:
    validate(LINE)

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")

    data = LINE.encode("utf-8")
    with open(out_path, "wb") as f:
        f.write(data)

    # Read-back check: what landed on disk must be exactly the line,
    # no trailing newline, no extra bytes.
    with open(out_path, "rb") as f:
        back = f.read()
    if back != data:
        raise RuntimeError(
            f"read-back mismatch: wrote {len(data)} bytes, "
            f"read back {len(back)} bytes"
        )

    print(f"wrote {len(LINE)} characters to {out_path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
