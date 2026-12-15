#!/usr/bin/env python3
"""Kitchen Perfumery: an inspired-by La Vie Est Belle DIY perfume recipe.

Writes one short, simple beginner recipe to /output/entry.txt.
No network, no external dependencies, Python 3.13 standard library only.
"""

import os

ENTRY = (
    "La Vie Est Belle, inspired-by: a beginner's kitchen perfume (30.0 g total).\n"
    "\n"
    "Top: blackcurrant 0.6 g, pear 0.9 g. "
    "Heart: iris 0.9 g, jasmine 0.9 g, orange blossom 1.2 g. "
    "Base: praline 0.5 g, vanilla 0.4 g, patchouli 0.3 g, tonka bean 0.3 g. "
    "Perfumer's alcohol 24.0 g. Concentrate 6.0 g + alcohol 24.0 g = 30.0 g.\n"
    "\n"
    "1. Weigh the 9 fragrance oils into a clean glass bottle. "
    "2. Pour in the alcohol, cap it and shake gently for 30 seconds. "
    "3. Rest it in a cool, dark place for 4 weeks, shaking once a week. "
    "4. Strain through a coffee filter into a spray bottle and enjoy.\n"
    "\n"
    "Patch test: dab one drop on your inner forearm and wait 24 hours; "
    "do not use it if your skin turns red or itchy."
)


def main() -> None:
    # Self-checks before writing: gate is 1-800 UTF-8 characters.
    assert 1 <= len(ENTRY) <= 800, f"entry is {len(ENTRY)} chars"
    # Verify the blend adds up: concentrate 6.0 g + alcohol 24.0 g = 30.0 g.
    top = 0.6 + 0.9
    heart = 0.9 + 0.9 + 1.2
    base = 0.5 + 0.4 + 0.3 + 0.3
    concentrate = round(top + heart + base, 1)
    assert concentrate == 6.0, f"concentrate is {concentrate} g"
    assert round(concentrate + 24.0, 1) == 30.0
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
