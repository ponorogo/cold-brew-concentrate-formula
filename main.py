#!/usr/bin/env python3
"""Write one cold brew concentrate recipe (at most 180 characters)."""

import os
from pathlib import Path

RECIPE = (
    "100g medium coffee, coarse crumbs, 600g water (1:6). Stir till wet, "
    "cover, steep 16h/20C. Paper-filter, no squeeze. Dilute 1:1 cold "
    "water. Secret: rest beans 10d; fresh CO2=bitter."
)


def main() -> None:
    assert 1 <= len(RECIPE) <= 180, len(RECIPE)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(RECIPE, encoding="utf-8")


if __name__ == "__main__":
    main()
