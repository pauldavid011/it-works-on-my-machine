"""Entry for the It Works on My Machine one-line excuse bounty.

Writes a single fixed excuse line to entry.txt inside the output
directory named by MAKEFUN_OUTPUT_DIR (falling back to /output).
"""

import os
import sys

LINE = (
    "My Mac ignores case, Linux doesn't, so Config.json loaded for me "
    "and vanished for the 3 a.m. deploy while the whole team watched."
)


def line_is_valid(text):
    """Check the one-line gate: 1-200 chars, one line, not blank."""
    if not 1 <= len(text) <= 200:
        return False
    if "\n" in text or "\r" in text:
        return False
    return bool(text.strip())


def main():
    # Gate first: an invalid line must never reach the output file.
    if not line_is_valid(LINE):
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8", newline="") as handle:
        handle.write(LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
