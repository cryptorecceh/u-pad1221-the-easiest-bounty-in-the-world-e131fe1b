#!/usr/bin/env python3
"""One word — the most beautiful, funniest, strangest single word.

Writes exactly one word to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output).
The entry is that one word and nothing else: no sentence, no extra spaces,
no trailing newline. Pure Python stdlib only; deterministic; no network;
no randomness.
"""

import os
import sys

WORD = "ineffable"


def check_word(word):
    """Return (ok, reason): the gate the entry must pass.

    Exactly one word: a single token, 1-280 chars, not only whitespace,
    no line breaks, no links.
    """
    if not word or not word.strip():
        return False, "empty or whitespace-only"
    if len(word) > 280:
        return False, "over 280 chars (%d)" % len(word)
    if len(word.split()) != 1:
        return False, "not exactly one word"
    if any(ch in word for ch in "\n\r\t"):
        return False, "contains a line break or tab"
    if "://" in word or word.startswith("www."):
        return False, "looks like a link"
    return True, None


def main(argv):
    if "--check" in argv:
        ok, reason = check_word(WORD)
        print("word: %s" % WORD)
        print("chars: %d" % len(WORD))
        print("valid: %s" % ("yes" if ok else "no"))
        if reason:
            print("reason: %s" % reason)
        return 0 if ok else 1
    ok, reason = check_word(WORD)
    if not ok:
        print("invalid word: %s" % reason, file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(WORD)
    os.chmod(path, 0o644)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
