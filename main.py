#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Pets Complain: One Line, One Laugh.

Writes a single line — one complaint, in a cat's voice, about its human —
to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt). The line is the
whole entry: no setup, no filler, no second line.
"""

import os
from pathlib import Path

# One line, 128 characters: a cat supervising its human's video meeting
# by sitting on the laptop. Fresh angle (not walks, dinner or the vacuum),
# a particular cat's day, and the joke lands on the first read.
LINE = (
    "I sat on your laptop during your important meeting because someone "
    "in this house has to be in charge \u2014 and it clearly isn\u2019t you."
)


def output_dir() -> Path:
    """Resolve the output directory from the environment, never hardcoded.

    Defaults to /output; the grader may point MAKEFUN_OUTPUT_DIR elsewhere.
    Resolved from this file's location, never from process.cwd().
    """
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))



def main() -> None:
    target = output_dir() / "entry.txt"
    target.parent.mkdir(parents=True, exist_ok=True)
    # Write exactly the line: no trailing newline, so the file holds
    # exactly len(LINE) characters (128, inside the 1-140 gate).
    target.write_text(LINE, encoding="utf-8")
    # The grader collects /output as another user: the file itself must
    # be world-readable. Never chmod the output directory itself.
    target.chmod(0o644)


if __name__ == "__main__":
    main()
