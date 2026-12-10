"""Phone Dies at 1%: One-Line Joke Contest.

Writes a single line (max 140 characters) to <output_dir>/entry.txt.
Standard library only, no network, no randomness, fully deterministic.
"""

import os
from pathlib import Path

JOKE = (
    "My phone died at 1% right as I typed 'I'm almost there' — my "
    "friends now think I ghosted them from their own driveway."
)


def build_joke() -> str:
    """Assemble the joke and reject accidental double spaces."""
    text = JOKE.strip()
    if "  " in text:
        raise ValueError("joke contains a double space")
    return text


def main() -> None:
    # The sealed gate accepts 1-140 characters of non-whitespace text.
    text = build_joke()
    if not text or len(text) > 140 or "\n" in text:
        raise ValueError("joke must be a single line of 1-140 characters")
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
