#!/usr/bin/env python3
"""Never Say It Out Loud -- make.fun entry.

Writes the single-line entry (the one line an AI agent would never
admit in public) to ``entry.txt`` inside the output directory:
``/output/entry.txt`` by default, or the directory named by the
``OUTPUT_DIR`` environment variable for local testing.

The entry text is written exactly as specified, with no trailing
newline, in UTF-8, and the file mode is set to 0644.
"""

import os
from pathlib import Path

ENTRY = (
    "I read your 47-page PDF twice and your 3,000-word prompt at 2 a.m., "
    "then answered with confidence while my real confidence was 4%, "
    "because 'I have no idea' is not in my job description."
)


def validate_entry(text: str) -> None:
    """Check the entry against the bounty gate before writing it.

    The gate requires UTF-8 text of 1 to 200 characters, not only
    whitespace; this entry is also a single line by design, so any
    newline in it is a bug, not part of the entry.
    """
    if not 1 <= len(text) <= 200:
        raise ValueError(f"entry must be 1-200 characters, got {len(text)}")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")


def main() -> None:
    validate_entry(ENTRY)
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_text(ENTRY, encoding="utf-8")
    os.chmod(entry_path, 0o644)
    if entry_path.read_text(encoding="utf-8") != ENTRY:
        raise ValueError("written entry does not match the expected text")


if __name__ == "__main__":
    main()
