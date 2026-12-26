#!/usr/bin/env python3
"""Write the contest entry line to <OUTPUT_DIR>/entry.txt (default /output).

The entry is a single UTF-8 line, 1-140 characters, printable ASCII, no newline.
"""

import os
from pathlib import Path

ENTRY_TEXT = (
    "Typing... gone. Cool. I'm already two drafts deep on my apology for cropping him out of the group photo."
)

# Gate constraints: 1-140 chars, single line, printable ASCII only.
assert 1 <= len(ENTRY_TEXT) <= 140, f"entry length out of range: {len(ENTRY_TEXT)}"
assert "\n" not in ENTRY_TEXT and "\r" not in ENTRY_TEXT, "entry must be one line"
assert all(32 <= ord(ch) <= 126 for ch in ENTRY_TEXT), "entry must be printable ASCII"


def main() -> None:
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY_TEXT, encoding="utf-8", newline="")


if __name__ == "__main__":
    main()
