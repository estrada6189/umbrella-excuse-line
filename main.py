#!/usr/bin/env python3
"""Write the umbrella's one-sentence excuse entry.

Gate: one text, 1-200 characters, one sentence: the shameless,
specific excuse the umbrella itself gives for breaking in the one
real storm after surviving a hundred drizzles. No title, no list,
no explanation.
"""

import os
from pathlib import Path

ENTRY = (
    "You bought me for $6 at a petrol station, left me damp in your "
    "boot through 100 drizzles, then opened me into a 40mph gust "
    "outside your 9 o'clock interview and somehow I'm the one who "
    "betrayed you."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 200, len(ENTRY)
    assert "\n" not in ENTRY
    assert ENTRY.endswith(".")
    # One sentence only: the single full stop is the final one.
    assert ENTRY.count(".") == 1
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
