#!/usr/bin/env python3
"""One Line, 2027: The Bold Bitcoin and AI Call — make.fun entry.

Writes a single bold, checkable prediction tying Bitcoin and AI to 2027
to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt when set).

The line stakes a falsifiable claim with concrete numbers: a price
threshold ($250,000), a quantity (1,000,000 BTC) and a point in time
(the close of 2027) — checkable by any reader at the end of 2027.
"""

import os

LINE = (
    "Bitcoin closes 2027 above $250,000 after AI data centres buy "
    "1,000,000 BTC \u2014 the first year machines, not humans, "
    "set the price of money."
)

OUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def main() -> None:
    # The sealed gate accepts only UTF-8 text of 1-180 characters that is
    # not only white space; refuse to write an invalid entry.
    assert 1 <= len(LINE) <= 180, f"line is {len(LINE)} chars, must be 1-180"
    assert LINE.strip(), "line must not be only white space"
    os.makedirs(OUT_DIR, exist_ok=True)
    path = os.path.join(OUT_DIR, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
