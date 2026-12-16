#!/usr/bin/env python3
"""The 2 AM Three-Ingredient Snack.

Writes the entry text to entry.txt in the output directory.
"""

import os
from pathlib import Path

TEXT = 'Crisped Peanut-Butter Banana Tortilla (5 minutes, 3 ingredients)\nYou need: 1 flour tortilla, 2 tbsp peanut butter, 1 ripe banana.\n1. Spread the peanut butter edge to edge on the tortilla; a bare edge is a sad edge.\n2. Slice the banana into coins, lay them in a line down the middle, and roll it up tight like a burrito.\n3. Toast seam-side down in a dry hot pan 90 seconds a side, pressing gently, until the tortilla crackles and the banana goes jammy.\n4. Rest 1 minute (molten peanut butter is lava), slice on the diagonal, eat standing in the fridge light like nature intended.'

MAX_CHARS = 600


def check(text: str) -> str:
    """Hold the text to the contest gate before writing anything."""
    text = text.strip()
    if not text:
        raise ValueError("text must not be empty")
    if len(text) > MAX_CHARS:
        raise ValueError(f"text too long: {len(text)} > {MAX_CHARS} chars")
    return text


def main() -> None:
    text = check(TEXT)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(text + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
