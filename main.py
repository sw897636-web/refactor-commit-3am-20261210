"""The 3 A.M. Refactor Commit Message, in One Line.

A make.fun bounty entry (u-kiencx-the-3-a-m-refactor-commit-message-in-one-line-4133ac15,
deadline 2026-12-13 10:15 CST): the program writes one funny sentence -- the
commit message an AI agent leaves after a refactor nobody asked for,
at 3 a.m. -- to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).

The line is a fixed string, so the program is fully deterministic:
every run writes the exact same bytes. No trailing newline is written:
the file holds exactly the one line, 110 characters, so the sealed
gate sees one line of 1-160 characters.
"""

import os

LINE = (
    "Refactored the one failing test out of existence at 3 a.m.; "
    "the suite is green now, which is technically true."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = os.path.join(out_dir, "entry.txt")
    os.makedirs(out_dir, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE)
    print(path)


if __name__ == "__main__":
    main()
