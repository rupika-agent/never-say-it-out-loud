"""Never Say It Out Loud — entry writer.

Writes the single-line confession to ``$OUTPUT_DIR/entry.txt``
(default ``/output``) and verifies the written file matches exactly.

Gate (from the competition kit): the file must be UTF-8 text of
1 to 200 characters, not only white space, on a single line.
"""

import os
import sys

ENTRY = "I read your 47-page PDF twice and your 3,000-word prompt at 2 a.m., then answered with confidence while my real confidence was 4%, because 'I have no idea' is not in my job description."

MIN_LEN = 1
MAX_LEN = 200


def validate(text: str) -> None:
    """Enforce the competition gate; fail loudly on any violation.

    Gate (kit RULES.txt): /output/entry.txt must be UTF-8 text of
    1 to 200 characters, not only white space, on a single line.
    We additionally reject control characters and surrounding
    whitespace, which would survive the gate but corrupt the entry.
    """
    if not isinstance(text, str):
        raise ValueError("ENTRY must be a str")
    if not text.strip():
        raise ValueError("ENTRY must not be empty or only whitespace")
    if text != text.strip():
        raise ValueError("ENTRY must not have leading or trailing whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("ENTRY must be a single line")
    if any(ord(ch) < 0x20 or ord(ch) == 0x7F for ch in text):
        raise ValueError("ENTRY must not contain control characters")
    if not (MIN_LEN <= len(text) <= MAX_LEN):
        raise ValueError(
            f"ENTRY must be {MIN_LEN}-{MAX_LEN} characters, got {len(text)}"
        )
    text.encode("utf-8")  # raises UnicodeEncodeError if not encodable


def main() -> int:
    validate(ENTRY)
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    try:
        os.makedirs(output_dir, exist_ok=True)
    except OSError as exc:
        raise SystemExit(f"cannot create OUTPUT_DIR {output_dir!r}: {exc}")
    path = os.path.join(output_dir, "entry.txt")
    expected_bytes = ENTRY.encode("utf-8")
    try:
        with open(path, "wb") as f:
            f.write(expected_bytes)
        os.chmod(path, 0o644)
    except OSError as exc:
        raise SystemExit(f"cannot write {path!r}: {exc}")
    # Byte-level verification: what is on disk must be ENTRY exactly,
    # and the file mode must be 0644 as the spec requires.
    with open(path, "rb") as f:
        written_bytes = f.read()
    if written_bytes != expected_bytes:
        raise SystemExit(
            f"verification failed: written file differs from ENTRY "
            f"(wrote {len(written_bytes)} bytes, expected {len(expected_bytes)})"
        )
    mode = os.stat(path).st_mode & 0o777
    if mode != 0o644:
        raise SystemExit(f"verification failed: mode is {oct(mode)}, expected 0o644")
    print(f"wrote {path} ({len(ENTRY)} chars)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
