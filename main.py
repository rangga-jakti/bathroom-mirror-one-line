#!/usr/bin/env python3
"""Write one bathroom-mirror note: sleepy chaos, then the warm part.

The joke is the morning inventory a partner actually notices, hair
with plans of its own and toothpaste on the chin, with coffee waiting
as proof of care. The turn, still my favorite face, is what makes it
a note worth keeping instead of a generic pep talk.
"""

import os
from pathlib import Path

LINE = (
    "Hey sleepyhead: hair has plans, chin has toothpaste, coffee has "
    "your name on it. Still my favorite face. Go get today."
)


def validate(line: str) -> None:
    """Check the line against the brief before anything is written."""
    assert "\n" not in line, "the entry must be a single line"
    assert 1 <= len(line) <= 140, "the gate allows 1 to 140 characters"
    assert line.strip() == line and line, "no padding, no empty entry"
    # The morning scene, the care, and the warm turn all have to land.
    assert line.startswith("Hey sleepyhead:"), "a real voice, first words"
    assert "hair has plans" in line, "the funny specific detail"
    assert "chin has toothpaste" in line, "the mirror detail"
    assert "coffee has your name on it" in line, "care, made concrete"
    assert "Still my favorite face" in line, "the warm turn"
    assert line.endswith("Go get today."), "send them out the door"
    assert line.count(".") == 3, "three short beats, glance-readable"


def main() -> None:
    validate(LINE)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
