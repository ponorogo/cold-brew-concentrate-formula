#!/usr/bin/env python3
"""Write the one-line cold brew concentrate formula to /output/entry.txt."""

import os

ENTRY = (
    "Hot-bloom cold brew: 100g coarse (raw-sugar) coffee + 30ml "
    "92°C water, 45s; add 670ml 4°C water (700ml), steep "
    "18h at 4°C, paper-filter, never squeeze; dilute 1:1, salt pinch."
)


def main() -> None:
    # Gate: one UTF-8 text, 1-180 characters, not only white space.
    assert ENTRY.strip() and "\n" not in ENTRY
    assert 1 <= len(ENTRY) <= 180, len(ENTRY)
    out = os.environ.get("ENTRY_OUT", "/output/entry.txt")
    parent = os.path.dirname(out)
    if parent:
        os.makedirs(parent, exist_ok=True)
    tmp = out + ".tmp"
    with open(tmp, "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    os.replace(tmp, out)


if __name__ == "__main__":
    main()
