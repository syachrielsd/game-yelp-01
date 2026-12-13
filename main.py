#!/usr/bin/env python3
"""One-line Yelp review by a game character rating the player."""
import os
import sys
from pathlib import Path

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

LINE = (
    "\u2605\u2605\u2606\u2606\u2606 Left his sworn sword AFK facing a tavern wall "
    "for 3 hours, returned, and asked why I look bored. I've named all 214 bricks."
)


def main() -> None:
    assert 1 <= len(LINE) <= 199, len(LINE)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
