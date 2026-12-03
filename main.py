"""Where the GPS Finally Gives Up — one line, the device confesses.

The line is built as three beats of one surrender, in the device's own
flat voice: it does not know where you are, it never did, and every
instruction it gave was a guess. Nothing else is written.
"""

import os
from pathlib import Path

# The three beats of the confession, in spoken order.
BEATS = (
    "I have no idea where you are.",
    "I never did.",
    "Every turn was a guess.",
)

# Gate from the competition rules: entry.txt must be UTF-8 text of
# 1 to 200 characters, not only white space.
MIN_CHARS = 1
MAX_CHARS = 200


def build_line() -> str:
    """Join the beats into the single line the GPS speaks.

    The join is a single space per beat boundary, so the spoken line
    reads as one breath with no double spaces and no trailing space.
    """
    line = " ".join(BEATS)
    if not MIN_CHARS <= len(line) <= MAX_CHARS:
        raise ValueError(f"line is {len(line)} chars, must be {MIN_CHARS}-{MAX_CHARS}")
    if not line.strip():
        raise ValueError("line must not be only white space")
    return line


def main() -> None:
    out_dir = Path(os.environ["MAKEFUN_OUTPUT_DIR"])
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    # Exact bytes, no trailing newline: the artifact is the line itself.
    target.write_bytes(build_line().encode("utf-8"))


if __name__ == "__main__":
    main()
