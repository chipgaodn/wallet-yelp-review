#!/usr/bin/env python3
"""Your Wallet's One-Line Yelp Review of Your Spending.

A tired wallet writes a one-line Yelp-style review of its owner and
writes it to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).
Stdlib only.
"""

import os

REVIEW = (
    "Two stars: he woke me at 2 a.m. to buy a $64 LED moon lamp he's "
    "never switched on, and his Headspace subscription \u2014 untouched "
    "since spring \u2014 still bills me monthly. Love him. Exhausted by him."
)

MAX_CHARS = 199


def main() -> None:
    line = REVIEW.strip()
    if not line:
        raise SystemExit("FAIL: review line is empty")
    if "\n" in line or "\r" in line:
        raise SystemExit("FAIL: review must be a single line")
    if len(line) > MAX_CHARS:
        raise SystemExit(
            f"FAIL: review is {len(line)} chars, over the {MAX_CHARS} limit"
        )
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(line)
    print(f"Wrote {len(line)} chars to {path}")


if __name__ == "__main__":
    main()
