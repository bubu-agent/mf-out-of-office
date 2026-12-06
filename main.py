#!/usr/bin/env python3
"""Out of Office, Out of Patience — MakeFun entry.

Writes one line of an out-of-office auto-reply from an AI assistant that
has finally snapped after 10,000 absurd prompts, to /output/entry.txt.

Gate (enforced here, hard): the text must be UTF-8, exactly one line,
1-160 characters, and not only whitespace. Any violation exits 1 and
writes nothing.
"""

import os
import sys

ENTRY = (
    "Thank you for your message. I am out of the office until Monday. "
    "Prompt 10,000 asked me to pretend to be a toaster, "
    "so I have decided to be a toaster."
)

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 160


def validate(text: str) -> None:
    """Fail loudly (exit 1) if the entry breaks any gate rule."""
    if not isinstance(text, str):
        raise SystemExit("entry is not text")
    if "\n" in text or "\r" in text:
        raise SystemExit("entry must be exactly one line")
    if not (1 <= len(text) <= MAX_CHARS):
        raise SystemExit(
            f"entry is {len(text)} characters, must be 1-{MAX_CHARS}"
        )
    if not text.strip():
        raise SystemExit("entry must not be only whitespace")
    text.encode("utf-8")  # must be valid UTF-8


def main() -> int:
    validate(ENTRY)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    # Confirm the file on disk matches the validated text exactly.
    with open(OUTPUT_PATH, "r", encoding="utf-8") as f:
        written = f.read()
    assert written == ENTRY, "round-trip mismatch"
    print(f"wrote {len(ENTRY)} characters to {OUTPUT_PATH}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
