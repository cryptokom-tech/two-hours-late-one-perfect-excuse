"""Two Hours Late, One Perfect Excuse — make.fun entry.

Writes one text message to $MAKEFUN_OUTPUT_DIR/entry.txt: the excuse a
person fires off to their boss after waking up two hours late.
Stdlib only, no network, deterministic.
"""

import os
import sys

LINE = "Sorry boss, I dreamt I was at work, so my brain clocked in and my body stayed in bed. Two hours late, on my way."

MAX_CHARS = 180
MAX_WORDS = 25

OUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")


def main() -> int:
    if not LINE.strip():
        print("entry line is blank", file=sys.stderr)
        return 1
    if len(LINE) > MAX_CHARS:
        print("entry line exceeds %d chars" % MAX_CHARS, file=sys.stderr)
        return 1
    if len(LINE.split()) > MAX_WORDS:
        print("entry line exceeds %d words" % MAX_WORDS, file=sys.stderr)
        return 1
    if "\n" in LINE or "\r" in LINE:
        print("entry line must be a single line", file=sys.stderr)
        return 1
    os.makedirs(OUT_DIR, exist_ok=True)
    path = os.path.join(OUT_DIR, "entry.txt")
    tmp = path + ".tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        f.write(LINE)
    os.replace(tmp, path)
    with open(path, encoding="utf-8") as f:
        written = f.read()
    if written != LINE:
        print("entry.txt differs from LINE", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
