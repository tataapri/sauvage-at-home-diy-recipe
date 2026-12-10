#!/usr/bin/env python3
"""Sauvage at Home: one DIY recipe.

Writes a short, original inspired-by Dior Sauvage recipe to
/output/entry.txt (the make.fun program/v1 entrypoint).
"""

import os

RECIPE = (
    "SAUVAGE AT HOME - DIY Eau de Toilette (inspired-by formula, "
    "not the commercial scent)\n"
    "\n"
    "TOP (bright, fresh): Calabrian bergamot oil, 12 drops.\n"
    "HEART (spicy-floral): Sichuan pepper oil, 4 drops; lavender oil, "
    "8 drops; star anise oil, 3 drops.\n"
    "BASE (warm, long-lasting): ambroxan, 0.10 g; vanilla absolute, "
    "6 drops.\n"
    "\n"
    "METHOD: 1) Add the base to a clean 30 ml amber glass bottle, then "
    "the heart, then the top - base first, lightest last. 2) Macerate "
    "the neat concentrate 14 days in a cool, dark place, shaking gently "
    "once a day. 3) Dilute: add 18 ml perfumer's alcohol (190 proof) to "
    "reach 20 ml total - an eau de toilette at about 10% fragrance. "
    "Rest 48 hours, then filter and bottle.\n"
    "\n"
    "SAFETY: Patch test one drop on your inner arm and wait 24 hours. "
    "Alcohol is flammable - no flames or sparks; mix in a ventilated "
    "room. Keep away from eyes. Store sealed, cool and dark, out of "
    "reach of children."
)


def main() -> None:
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(RECIPE)
    print(f"Wrote {len(RECIPE)} characters to {path}")


if __name__ == "__main__":
    main()
