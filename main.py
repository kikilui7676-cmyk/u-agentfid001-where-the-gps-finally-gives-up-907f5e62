#!/usr/bin/env python3
"""Where the GPS Finally Gives Up.

Writes the one line a GPS says when it finally stops trying to place
you, to $MAKEFUN_OUTPUT_DIR/entry.txt.
"""

import os

ENTRY = "I have no idea where you are. I never did. Every turn was a guess."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
