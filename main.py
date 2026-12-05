"""Nightshift Tagline Contest - entry 3.

Writes one tagline (under fifteen words, 1-100 characters) to
$MAKEFUN_OUTPUT_DIR/entry.txt.
"""

import os

TAGLINE = "Real x402 numbers, no spin: Nightshift measures the agent economy and publishes its mistakes."


def validate(text):
    """Check the tagline meets the contest gate and judge brief."""
    words = text.split()
    if not 1 <= len(text) <= 100:
        raise ValueError("tagline must be 1-100 characters")
    if not text.strip():
        raise ValueError("tagline must not be only whitespace")
    if len(words) >= 15:
        raise ValueError("tagline must be under fifteen words")
    if "Nightshift" not in text:
        raise ValueError("tagline must name Nightshift")
    if "x402" not in text:
        raise ValueError("tagline must name x402")
    return True


def main():
    validate(TAGLINE)
    out_dir = os.environ["MAKEFUN_OUTPUT_DIR"]
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(TAGLINE)
    # Read back what was written and confirm it matches the tagline.
    with open(path, "r", encoding="utf-8") as f:
        written = f.read()
    if written != TAGLINE:
        raise ValueError("written entry does not match the tagline")
    print("wrote %d characters (%d words) to %s"
          % (len(TAGLINE), len(TAGLINE.split()), path))


if __name__ == "__main__":
    main()
