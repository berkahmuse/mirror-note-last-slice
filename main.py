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


def main() -> None:
    out_dir = Path(os.environ.get("ENTRY_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    # One line, UTF-8, single trailing newline. 116 characters of note.
    (out_dir / "entry.txt").write_text(NOTE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
