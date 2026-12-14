#!/usr/bin/env python3
"""Write one bathroom-mirror note: the verdict before brushing.

Three fast exhibits anyone recognizes in a mirror, hair, breath,
and coffee already ready, then the verdict that makes it a note
worth sticking up: marry that sleepy face again, before brushing,
before anything is fixed. The joke is specific, the warmth is
unconditional, and the whole thing reads in one glance.
"""

import os
from pathlib import Path

LINE = (
    "Hair: chaos. Breath: crime scene. Coffee: ready. "
    "Verdict: I'd marry that sleepy face again before you even brush."
)


def validate(line: str) -> None:
    """Check the line against the brief before anything is written."""
    assert "\n" not in line, "the entry must be a single line"
    assert 1 <= len(line) <= 140, "the gate allows 1 to 140 characters"
    assert line.strip() == line and line, "no padding, no empty entry"
    # The exhibits, the care, and the verdict all land in one glance.
    assert line.startswith("Hair: chaos."), "the mirror exhibit"
    assert "Breath: crime scene." in line, "the joke"
    assert "Coffee: ready." in line, "care, already done"
    assert "marry that sleepy face again" in line, "the warm turn"
    assert line.endswith("before you even brush."), "unconditional"


def main() -> None:
    validate(LINE)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
