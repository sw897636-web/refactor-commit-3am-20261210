#!/usr/bin/env python3
"""Write the 3 a.m. refactor commit message to entry.txt.

The line is a fixed string, so every run produces byte-identical output.
"""

import os

LINE = "Nobody asked for a 3 a.m. refactor, so I promoted the failing test to a comment. Comments can't fail. Excellent work, me."

# Sealed gate: one line, 1-160 characters. Fail fast if the line ever drifts.
assert 1 <= len(LINE) <= 160 and "\n" not in LINE, "entry must be one line of 1-160 chars"


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE)
    print(path)


if __name__ == "__main__":
    main()
