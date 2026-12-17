#!/usr/bin/env python3
"""The Perfect Iced Matcha Latte in Grams.

Entry for the make.fun bounty
u-anhtan7d123-the-perfect-iced-matcha-latte-in-grams-115b8fd0.

Writes one short iced matcha latte recipe to entry.txt in the output
directory: $MAKEFUN_OUTPUT_DIR when the runner sets it, otherwise
/output. Deterministic, standard library only.

The recipe is built for the judge brief, most important first: a
short, simple DIY recipe in grams using ceremonial matcha, water,
milk and sweetener; clear gram quantities that make a balanced
drink (4g matcha whisked in 60g water is a true 1:15, poured over
180g cold milk with 10g agave syrup and 120g ice); no unnecessary
ingredients; whisking and layering in a clear order (sift, paste
with half the water, M/W whisk to froth, sweetened milk and ice
first, matcha poured slowly over the ice to layer); and one sharp
temperature/ratio tip (80C water, never boiling - above 85C matcha
turns bitter - at a 1:15 matcha-to-water ratio).

The text is plain ASCII, 490 characters, inside the 1-500 gate
whether the gate counts characters or bytes.
"""

import os

ENTRY = (
    "Perfect Iced Matcha Latte: Sift 4g ceremonial matcha into a "
    "bowl. Whisk in half of 60g water at 80C to a paste, add the "
    "rest, then whisk fast in an M/W motion 20 seconds until frothy "
    "and lump-free. In a glass, stir 10g agave syrup into 180g cold "
    "whole milk, fill with 120g ice, and pour the matcha slowly "
    "over the ice so it layers green on top. Stir before "
    "drinking. Tip: never use boiling water - above 85C matcha "
    "turns bitter; 80C and a 1:15 matcha-to-water ratio keep it "
    "sweet and silky."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
