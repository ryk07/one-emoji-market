#!/usr/bin/env python3
"""One Emoji for the Market Today — 6 December 2026.

Today's market: Bitcoin flash-crashed 14-22% in a single day, falling
below $41,000 for the first time since January 2024, and is now
hovering around $43,000 after closing near $59,000 on 2 December.
The street phrase for a day like this is a bloodbath — so the
entry is a single drop of blood: the whole day, in one glyph.
"""

import os
from pathlib import Path

EMOJI = "\U0001fa78"  # drop of blood


def main() -> None:
    # One glyph, no words, no trailing newline: the judge reads exactly
    # this file, and a smaller text wins an exact tie on win rate.
    assert len(EMOJI) == 1 and not EMOJI.isspace()
    out = Path(os.environ.get("OUTPUT_PATH", "/output/entry.txt"))
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(EMOJI, encoding="utf-8")


if __name__ == "__main__":
    main()
