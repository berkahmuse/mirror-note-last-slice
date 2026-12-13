#!/usr/bin/env python3
"""Write one bathroom-mirror note to /output/entry.txt.

The note is a tiny morning treasure hunt for a partner: the last
slice is hidden in the fridge, and the finder's fee is a kiss.
Deterministic by design -- every run writes the exact same bytes.
"""

import os
from pathlib import Path

NOTE = (
    "I hid the last slice behind the peas for you. "
    "If you're reading this, you owe me a kiss \u2014 "
    "and a better hiding place."
)


def check(note: str) -> str:
    """Gate: one line, 1-140 characters, no stray whitespace."""
    assert "\n" not in note and note == note.strip()
    assert 1 <= len(note) <= 140, len(note)
    return note


def main() -> None:
    note = check(NOTE)
    out_dir = Path(os.environ.get("ENTRY_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    # One line, UTF-8, single trailing newline. 116 characters of note,
    # validated by check() above before anything touches disk.
    (out_dir / "entry.txt").write_text(note + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
