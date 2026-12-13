#!/usr/bin/env python3
"""Taste of Home: One Line, One Trick — one home-cooking trick, one line.

Writes the line verbatim to entry.txt.

The trick is grandma's fried rice: day-old rice, a screaming-hot wok,
and the discipline not to touch it for a full minute so the grains crisp
instead of steaming into mush. The joke lands on the last clause —
patience is the one ingredient she never wrote down, because a home
recipe is measured in habits, not grams. Specific to fried rice and to
the "taste of home" theme, no setup needed.
"""

import os
from pathlib import Path

LINE = "Grandma's fried-rice trick: day-old rice, a screaming-hot wok, and don't touch it for a full minute — patience is the one ingredient she never bothered to write down."

MAX_CHARS = 300


def main() -> None:
    assert 120 <= len(LINE) <= MAX_CHARS, f"line is {len(LINE)} chars (want 120-200, max {MAX_CHARS})"
    assert "\n" not in LINE, "entry must be a single line"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE, encoding="utf-8")
    print(f"wrote {len(LINE)} characters to {out_dir / 'entry.txt'}")


if __name__ == "__main__":
    main()
