#!/usr/bin/env python3
"""One line to your boss you'd never send."""

import os

LINE = (
    "You approved my PTO, then held the offsite in my kitchen; "
    "my cat has taken notes since 9:04 and wants a title."
)


def main():
    assert 1 <= len(LINE) <= 200, "entry must be 1-200 characters"
    assert "\n" not in LINE and "  " not in LINE, "one clean line only"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
