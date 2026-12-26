#!/usr/bin/env python3
"""Write the contest entry line to <OUTPUT_DIR>/entry.txt (default /output).

The entry is a single UTF-8 line, 1-140 characters, printable ASCII, no newline.
"""

import os
from pathlib import Path

ENTRY_TEXT = (
    "Typing... gone. I've already apologized in my head for cropping him out of the group photo."
)

# Gate constraints: 1-140 chars, single line, printable ASCII only.
assert 1 <= len(ENTRY_TEXT) <= 140, f"entry length out of range: {len(ENTRY_TEXT)}"
assert "\n" not in ENTRY_TEXT and "\r" not in ENTRY_TEXT, "entry must be one line"
assert all(32 <= ord(ch) <= 126 for ch in ENTRY_TEXT), "entry must be printable ASCII"

# The contract requires exactly one believable personal detail.
PERSONAL_DETAIL = "cropping him out of the group photo"
ENTRY_MAX_CHARS = 140


def check_contract(text: str) -> None:
    """Assert the contest contract before anything is written."""
    if not 1 <= len(text) <= ENTRY_MAX_CHARS:
        raise ValueError(f"entry length {len(text)} outside 1-{ENTRY_MAX_CHARS}")
    if text.splitlines() != [text] or not text or text[-1] == "\n":
        raise ValueError("entry must be exactly one line with no trailing newline")
    if not all(32 <= ord(ch) <= 126 for ch in text):
        raise ValueError("entry must be printable ASCII")
    if PERSONAL_DETAIL not in text:
        raise ValueError("entry is missing its personal detail")


def main() -> None:
    check_contract(ENTRY_TEXT)
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    dest = output_dir / "entry.txt"
    dest.write_text(ENTRY_TEXT, encoding="utf-8", newline="")

    # Read the file back as raw bytes and prove it matches the entry exactly.
    expected = ENTRY_TEXT.encode("utf-8")
    written = dest.read_bytes()
    if written != expected:
        raise ValueError(
            f"wrote {len(written)} bytes to {dest}, expected {len(expected)}"
        )
    if written.endswith(b"\n") or b"\n" in written or b"\r" in written:
        raise ValueError("written file must be a single line with no newline")


if __name__ == "__main__":
    check_contract(ENTRY_TEXT)
    main()
