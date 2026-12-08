#!/usr/bin/env python3
"""Write one system-prompt line for AI coding agents to /output/entry.txt.

The line targets the hallucinated-API failure mode: never trust a library
call recalled from memory; check the installed version's real signature
first, then say what could not be confirmed.
"""

import hashlib
import os

SENTENCE = "Never trust a library call from memory: check the installed version's real signature first, then say what you could not confirm."
EXPECTED_SHA256 = "efdb4a8feb0ffd102dedb41a14e398fa794afcec76f71f3ff22e7a80368d2405"
EXPECTED_CHARS = 128


def main():
    data = SENTENCE.encode("utf-8")
    if len(SENTENCE) != EXPECTED_CHARS:
        raise SystemExit(
            f"sentence is {len(SENTENCE)} chars, expected {EXPECTED_CHARS}"
        )
    if hashlib.sha256(data).hexdigest() != EXPECTED_SHA256:
        raise SystemExit("sentence hash mismatch")
    if not 1 <= len(SENTENCE) <= 200:
        raise SystemExit("sentence outside the 1-200 character gate")
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(SENTENCE)
    with open(path, "rb") as f:
        written = f.read()
    if hashlib.sha256(written).hexdigest() != EXPECTED_SHA256:
        raise SystemExit("written entry.txt does not match the pinned hash")
    print(f"wrote {len(written)} bytes to {path}: {SENTENCE}")


if __name__ == "__main__":
    main()
