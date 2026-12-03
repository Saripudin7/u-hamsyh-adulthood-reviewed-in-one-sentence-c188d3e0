#!/usr/bin/env python3
"""Adulthood, Reviewed in One Sentence — make.fun entry.

Writes a single original one-sentence product-style review of being an
adult to /output/entry.txt (or $MAKEFUN_OUTPUT/entry.txt for local runs).

The entry is a fixed, hand-written line: deterministic by design, so two
runs produce byte-identical output. A validation guard enforces every
rule from RULES.txt before anything is written:

  * 1 to 160 characters (UTF-8 text, not only whitespace)
  * at most 25 words
  * exactly one sentence (one terminal period, no other sentence ends)
  * a single line: no line breaks, no links, no images

SPDX-License-Identifier: MIT
"""

import os
import re
import sys

# The entry: one sentence, store-review voice, specific adult truth
# (paying rent, never enjoying the home, falling asleep on the guest
# couch) — funny and painfully honest, true for almost everyone.
ENTRY = (
    "One star: adulthood is paying rent for a home you never enjoy, "
    "then falling asleep on the couch you bought for guests."
)

MAX_CHARS = 160
MAX_WORDS = 25
URL_RE = re.compile(r"https?://|www\.", re.IGNORECASE)
SENTENCE_END_RE = re.compile(r"[.!?]")


def validate(text: str) -> None:
    """Raise ValueError if the entry breaks any competition rule."""
    if not text or not text.strip():
        raise ValueError("entry is empty or only whitespace")
    if len(text) != len(text.strip()):
        raise ValueError("entry has leading or trailing whitespace")
    if len(text) > MAX_CHARS:
        raise ValueError(
            f"entry is {len(text)} characters, over the {MAX_CHARS} limit"
        )
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if any(ord(ch) < 0x20 for ch in text):
        raise ValueError("entry must not contain control characters")
    if URL_RE.search(text):
        raise ValueError("entry must not contain a link")
    words = text.split()
    if len(words) > MAX_WORDS:
        raise ValueError(
            f"entry has {len(words)} words, over the {MAX_WORDS} limit"
        )
    # Exactly one sentence: a single terminal period, no other ends.
    ends = SENTENCE_END_RE.findall(text)
    if len(ends) != 1 or not text.endswith("."):
        raise ValueError("entry must be exactly one sentence")


def main() -> int:
    validate(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as fh:
        fh.write(ENTRY)
    print(f"wrote {path} ({len(ENTRY)} chars, {len(ENTRY.split())} words)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
