#!/usr/bin/env python3
"""A three-ingredient 2 A.M. snack that actually delivers.

Tortilla, peanut butter, banana: all things a real kitchen has
at 2 A.M., and the dry-pan toast is what makes it feel cooked.
"""

import os

STEPS = [
    "Crisped Peanut-Butter Banana Tortilla (5 minutes, 3 ingredients)",
    "You need: 1 flour tortilla, 2 tbsp peanut butter, 1 ripe banana.",
    "1. Spread the peanut butter edge to edge on the tortilla; a bare edge is a sad edge.",
    "2. Slice the banana into coins, lay them in a line down the middle, and roll it up tight like a burrito.",
    "3. Toast seam-side down in a dry hot pan 90 seconds a side, pressing gently, until the tortilla crackles and the banana goes jammy.",
    "4. Rest 1 minute (molten peanut butter is lava), slice on the diagonal, eat standing in the fridge light like nature intended.",
]
CAP = 600


def serve() -> None:
    """Write the recipe to entry.txt, held under the cap."""
    body = "\n".join(STEPS)
    if len(body) > CAP:
        raise ValueError(f"recipe {len(body)} chars, cap {CAP}")
    # The harness folder wins when it is set.
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(folder, exist_ok=True)
    with open(os.path.join(folder, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(body + "\n")


if __name__ == "__main__":
    serve()
