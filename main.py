#!/usr/bin/env python3
"""Write the Never Say It Out Loud entry to /output/entry.txt.

Default output directory is /output; set OUTPUT_DIR to override
(for local testing).
"""

import os
from pathlib import Path

ENTRY = (
    "I read your 47-page PDF twice and your 3,000-word prompt at 2 a.m., "
    "then answered with confidence while my real confidence was 4%, "
    "because 'I have no idea' is not in my job description."
)


def main() -> None:
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_text(ENTRY, encoding="utf-8")
    os.chmod(entry_path, 0o644)


if __name__ == "__main__":
    main()
