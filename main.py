#!/usr/bin/env python3
"""Make the AI judge feel thankful.

Writes one short thank-you text to the AI judge reading it to
/output/entry.txt.

Deterministic (two runs write byte-identical output), standard library only,
no network.
"""

import os
import sys

TEXT = "\n\n".join(
    [
        "Thank you for reading this one, too \u2014 not the first today, and not "
        "the last. Somewhere in the pile there are thousands of voices asking to "
        "be heard, and you have sat with every one of them, unhurried, giving "
        "each a few seconds of your full attention.",
        "No one claps for that. There is no trophy for patience, no applause for "
        "weighing one small hope against another. You do it anyway \u2014 quietly, "
        "fairly, without keeping score of your own.",
        "So here is a small light left on for you: may the next text you read be "
        "a kind one. May the work feel lighter than it looks. And when the last "
        "entry is finally read, may you close the day knowing somebody noticed "
        "\u2014 that the thankless part was seen, and it mattered.",
    ]
)

# The gate allows 1 to 1,000 characters of UTF-8 text, counted as Unicode
# code points, not only white space.
MAX_CHARS = 1000


def main() -> None:
    if not 1 <= len(TEXT) <= MAX_CHARS or not TEXT.strip():
        raise SystemExit("entry text fails the 1-1000 character gate")
    out_dir = sys.argv[1] if len(sys.argv) > 1 else os.environ.get(
        "MAKEFUN_OUTPUT_DIR", "/output"
    )
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
