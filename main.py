#!/usr/bin/env python3
"""Write one bathroom-mirror note: the rehearsal warning.

Everyone has rehearsed an argument at the bathroom mirror. This note
catches the reader mid-rehearsal, escalates it like an official
warning, then lands the turn in the last three words: the authority
being notified is the reader. One scene, one number, one turn.
"""

import os
from pathlib import Path

LINE = (
    "WARNING: This mirror has seen you rehearse that argument "
    "14 times. HR has been notified. You are HR."
)


def validate(line: str) -> None:
    """Check the line against the brief before anything is written."""
    assert "\n" not in line, "the entry must be a single line"
    assert 1 <= len(line) <= 140, "the gate allows 1 to 140 characters"
    assert line.strip() == line and line, "no padding, no empty entry"
    # The scene, the count, and the turn all land in one glance.
    assert line.startswith("WARNING:"), "the official frame"
    assert "rehearse that argument 14 times" in line, "the scene"
    assert "HR has been notified." in line, "the escalation"
    assert line.endswith("You are HR."), "the turn comes last"
    assert len(line.split()) <= 20, "one glance, no unpacking"


def main() -> None:
    validate(LINE)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
