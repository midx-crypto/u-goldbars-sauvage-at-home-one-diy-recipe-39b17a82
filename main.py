#!/usr/bin/env python3
"""Sauvage at Home: one DIY recipe.

Writes a short, original inspired-by recipe that recreates the Dior
Sauvage scent at home from its public notes, to /output/entry.txt.
Standard library only, deterministic: the same bytes every run.
"""

import os

RECIPE = (
    "SAUVAGE AT HOME - inspired-by EdT, 10%. Concentrate (88 drops = 4.4 ml) "
    "in amber glass: Calabrian bergamot 24 drops, lavender 18, ambroxan 10% "
    "dilution 20, vanilla absolute 10% dilution 16, Sichuan pepper 6, "
    "star anise 4. Count drops with a pipette. Mix base first (ambroxan, "
    "vanilla), then heart (lavender, pepper, anise), then top (bergamot); "
    "swirl gently. Macerate 4 weeks, cool and dark, shaking weekly. Dilute "
    "with 40 ml perfumer's alcohol (96%), rest 48 hours, filter if cloudy - "
    "final about 10% EdT. Label the bottle with the date. The bergamot "
    "opens bright, the peppered lavender heart follows, the ambroxan-vanilla "
    "base dries warm. Safety: patch-test the diluted blend on your inner "
    "forearm 24 h before wearing; alcohol is flammable - no flame, ventilate "
    "while mixing; store dark, cool, away from children and pets; stop use "
    "if skin irritates."
)


def main():
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(RECIPE)
    print("wrote %s (%d chars)" % (path, len(RECIPE)))


if __name__ == "__main__":
    main()
