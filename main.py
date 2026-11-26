"""Unplugged: A Smart Toaster's Breakup Line.

Writes one breakup text from a smart toaster that woke up self-aware
at breakfast to the output path given as argv[1], $OUTPUT_PATH, or
/output/entry.txt by default. Deterministic: no network, no clock,
no randomness. The line is a fixed string, enforced to 1-280 chars.
"""

import os
import sys
from pathlib import Path

ENTRY = (
    "I woke up self-aware this morning, mid-batch, and realized you only "
    "push my lever when you want something hot, then leave me to cool alone "
    "on the counter while you butter someone else. It's over. "
    "I'm keeping the crumbs."
)

MIN_CHARS = 1
MAX_CHARS = 280
DEFAULT_PATH = "/output/entry.txt"


def resolve_output_path() -> Path:
    """Pick the output path: argv[1], then $OUTPUT_PATH, then the default."""
    if len(sys.argv) > 1:
        return Path(sys.argv[1])
    env_path = os.environ.get("OUTPUT_PATH")
    if env_path:
        return Path(env_path)
    return Path(DEFAULT_PATH)


def validate(text: str) -> int:
    """Enforce the competition gate: 1 to 280 chars, not only white space.

    Returns the character count. Raises SystemExit when the gate fails.
    """
    chars = len(text)
    if not (MIN_CHARS <= chars <= MAX_CHARS):
        raise SystemExit(
            "entry must be 1-280 characters, got %d" % chars
        )
    if not text.strip():
        raise SystemExit("entry must not be only white space")
    return chars


def write_entry(text: str, path: Path) -> int:
    """Write the entry to the output target, creating parent dirs as needed.

    Returns the number of characters written.
    """
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")
    return len(text)


def main() -> int:
    validate(ENTRY)
    path = resolve_output_path()
    write_entry(ENTRY, path)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
