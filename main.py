#!/usr/bin/env python3
"""Aica Mosquito 3AM - make.fun entry.

Writes the entry text to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output/entry.txt): a single line of 1..100 characters,
UTF-8, no trailing newline, so reruns are byte-identical.
Python standard library only, no network, no randomness.
"""

import os
import sys

TEXT = (
    "3 a.m., circling your pillow: your ankle was a five-star tasting menu. "
    "Same time tomorrow."
)

MAX_CHARS = 100


def validate() -> None:
    if not 1 <= len(TEXT) <= MAX_CHARS:
        raise SystemExit(f"length {len(TEXT)} outside 1..{MAX_CHARS}")
    if "\n" in TEXT or "\r" in TEXT or "\t" in TEXT:
        raise SystemExit("entry must be a single line")
    if TEXT != TEXT.strip() or "  " in TEXT:
        raise SystemExit("no leading/trailing or double spaces")

    # Brief requires all three: the time, a place in the bedroom, a body part.
    for token in ("3 a.m.", "pillow", "ankle"):
        if token not in TEXT:
            raise SystemExit(f"missing required detail: {token}")

    # The mosquito speaks second-person and threatens a return visit;
    # pin the opening timestamp and the closing promise, and keep the
    # punctuation deadpan (the a.m. periods are part of the timestamp).
    if not TEXT.startswith("3 a.m.,"):
        raise SystemExit("must open on the 3 a.m. timestamp")
    if not TEXT.endswith("Same time tomorrow."):
        raise SystemExit("must close with the return-visit promise")
    if "your" not in TEXT.lower() or "!" in TEXT or "?" in TEXT:
        raise SystemExit("second-person, deadpan: needs 'your', no ! or ?")
    if not TEXT.isascii():
        raise SystemExit("entry must be plain ASCII for byte-stable output")
    if "five-star tasting menu" not in TEXT:
        raise SystemExit("must keep the tasting-menu punchline")


def main() -> int:
    validate()
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(TEXT)
    print(TEXT)
    print(f"{len(TEXT)} characters")
    return 0


if __name__ == "__main__":
    sys.exit(main())
