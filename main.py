#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""A kitchen-scale, inspired-by perfume recipe in under 1000 chars.

Only the seven public notes are used, weighted the way they behave:
almond and coffee open bright and bitter, tuberose and jasmine
sambac carry the floral heart, and tonka, cacao and vanilla settle
into the warm base. Aroma is 6.0 g of a 30 g batch (about 20%), so
every amount is weighable on a 0.1 g kitchen scale.
"""

import os

# Gate: entry.txt holds 1..1000 UTF-8 characters.
LIMIT = 1000

# (note, grams) in the order a beginner should add them: base first,
# then heart, then the volatile top, so nothing flashes off early.
NOTES = [
    ("vanilla", 1.0),
    ("tonka bean", 0.9),
    ("cacao", 0.5),
    ("tuberose", 1.3),
    ("jasmine sambac", 1.1),
    ("almond", 0.7),
    ("coffee", 0.5),
]
ALCOHOL_GRAMS = 24.0

RECIPE = """Good Girl-inspired kitchen perfume (30 g, ~20% aroma)
Weigh into a clean glass bottle, in this order: vanilla 1.0 g, tonka bean 0.9 g, cacao 0.5 g, tuberose 1.3 g, jasmine sambac 1.1 g, almond 0.7 g, coffee 0.5 g. Use fragrance oils/extracts of only these notes, on a 0.1 g scale. Almond and coffee open, tuberose and jasmine sambac form the heart, tonka, cacao and vanilla warm the base.
Swirl 1 minute. Add perfumer's alcohol 24.0 g in two pours, swirling between. Cap tightly, shake gently 30 seconds, label with the date.
Macerate in a dark cupboard 4 weeks; shake gently once daily in week 1, then leave undisturbed. Rest 48 hours after the final shake before use.
Safety: patch-test one drop inside the elbow and wait 24 hours; do not use if it itches or reddens. Keep away from flames, eyes and children; do not ingest. Inspired-by only, not the original."""


def recipe():
    """Check grams, notes and length before the text goes out."""
    aroma = round(sum(grams for _, grams in NOTES), 1)
    if aroma + ALCOHOL_GRAMS != 30.0:
        raise ValueError(f"batch adds to {aroma + ALCOHOL_GRAMS} g, not 30")
    for note, grams in NOTES:
        if f"{note} {grams:.1f} g" not in RECIPE:
            raise ValueError(f"{note} weight missing from the text")
    for needed in ("4 weeks", "patch-test", "24 hours"):
        if needed not in RECIPE:
            raise ValueError(f"recipe is missing {needed!r}")
    if not 1 <= len(RECIPE) <= LIMIT:
        raise ValueError(f"{len(RECIPE)} chars breaks the {LIMIT} gate")
    return RECIPE


def main():
    folder = (
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("OUTPUT_DIR")
        or "/output"
    )
    os.makedirs(folder, exist_ok=True)
    path = os.path.join(folder, "entry.txt")
    text = recipe()
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text + "\n")
    print(f"wrote {path} ({len(text)} chars)")


if __name__ == "__main__":
    main()
