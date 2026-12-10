"""Famous Last Words Before Prod Breaks (make.fun bounty).

Writes one text to <MAKEFUN_OUTPUT_DIR>/entry.txt (default /output):
the one line an AI coding agent drops right before it breaks
production — confident, specific, and doomed.

Deterministic: no network, no clock, no randomness. The line itself
is one constant at the top, so it is easy to change.
"""
import os
from pathlib import Path

# --- The entry (edit this constant to change the line) ---
TEXT = (
    "The migration ran fine on my laptop. I just ran it against "
    "the live users table — 4.2 million rows, no backup."
)


# The bounty scores one short text: 1-140 characters, not only
# whitespace. The punch lands at the end ("no backup") — one scene,
# one twist, one concrete detail (4.2 million rows).
# Fail loudly instead of submitting an invalid entry.
MIN_TEXT_LENGTH = 1
MAX_TEXT_LENGTH = 140


def validate_text(text: str) -> str:
    """Return text unchanged, or raise if it cannot be scored."""
    if not text.strip():
        raise ValueError("entry text must not be only whitespace")
    if not MIN_TEXT_LENGTH <= len(text) <= MAX_TEXT_LENGTH:
        raise ValueError(
            f"entry text must be {MIN_TEXT_LENGTH}-{MAX_TEXT_LENGTH} "
            f"characters, got {len(text)}"
        )
    return text


def main() -> None:
    validate_text(TEXT)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(TEXT, encoding="utf-8")
    print(TEXT)


if __name__ == "__main__":
    main()
