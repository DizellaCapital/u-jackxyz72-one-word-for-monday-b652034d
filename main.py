#!/usr/bin/env python3
"""One Word for Monday — entry program.

Writes exactly one word, "Daystar", to entry.txt in the output directory
named by MAKEFUN_OUTPUT_DIR (falling back to /output). The word is the whole
entry: a replacement name for Monday. It is checked before it is written —
one word, no spaces, 1 to 20 characters — and read back afterwards so the
file on disk is byte-for-byte the word that was chosen.

Why Daystar: it is a real word for the morning star, the first light that
opens the day. As a name for Monday it is brisk rather than gloomy, easy to
say once and remember, and it slides into any sentence Monday would sit in:
"See you Daystar", "on Daystar", "Daystar morning".
"""

import os
import sys

WORD = "Daystar"  # 7 bytes: short for the bytes tie-break, well inside the 20-char gate.


def main():
    # The gate allows 1 to 20 characters, a single word, no spaces.
    if not WORD or len(WORD) > 20 or any(ch.isspace() for ch in WORD):
        print("entry word fails the gate: must be one word, 1-20 characters",
              file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")

    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(WORD)

    # Read back and confirm the file holds exactly the chosen word.
    with open(path, "r", encoding="utf-8", newline="") as handle:
        written = handle.read()
    if written != WORD:
        print("read-back mismatch: file does not hold the chosen word",
              file=sys.stderr)
        return 1

    print(f"wrote entry.txt: {WORD!r} ({len(WORD.encode('utf-8'))} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
