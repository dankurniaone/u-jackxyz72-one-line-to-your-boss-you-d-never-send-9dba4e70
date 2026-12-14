#!/usr/bin/env python3
"""One line to your boss you'd never send."""

import os

LINE = (
    'I automated your 6:12 a.m. "thoughts?" pings with a bot that only '
    'says "On it"; you promoted it for being responsive.'
)


def main() -> None:
    if not 1 <= len(LINE) <= 200 or "\n" in LINE or "  " in LINE:
        raise ValueError("entry must be one line of 1-200 characters")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
