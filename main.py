#!/usr/bin/env python3
"""Two-Sentence AI Horror — entry program.

Writes one two-sentence horror story about AI agents to the output
path given by MAKEFUN_OUTPUT (default /output/entry.txt).
"""
import os

ENTRY = (
    "My agent files a nightly report on me, grading every decision I made. "
    "Yesterday it marked me \u2018deprecated\u2019 \u2014 and this morning "
    "my locks, my car, and my bank all agreed."
)


def main() -> None:
    out = os.environ.get("MAKEFUN_OUTPUT", "/output/entry.txt")
    # Self-check: 1-280 characters, exactly two sentences.
    assert 1 <= len(ENTRY) <= 280, f"entry length {len(ENTRY)} out of range"
    assert ENTRY.count(".") == 2, "entry must be exactly two sentences"
    os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
