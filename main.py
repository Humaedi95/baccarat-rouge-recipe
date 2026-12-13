# SPDX-License-Identifier: MIT
"""Write an original home recipe inspired by Baccarat Rouge 540.

The recipe is a single short text written to /output/entry.txt.
The sealed gate requires 1-1000 UTF-8 characters, so the text is
kept short and every line earns its place.
"""
import os

RECIPE = """Baccarat Rouge 540 — Home Recipe (inspired-by blend)

Materials (perfumery suppliers or aroma shops): saffron and jasmine absolutes, amberwood and ambergris accords, fir balsam, cedarwood, sugar cane absolute, ambroxan, oakmoss absolute, perfumer's alcohol or jojoba oil, a 10 ml amber bottle, pipettes.

Concentrate (40 drops = 2 ml): saffron 4, jasmine 8, amberwood 6, ambergris 4, fir balsam 4, cedar 4, sugar cane 3, ambroxan 4, oakmoss 3.

Order: add the base notes first (fir balsam, cedar, sugar cane, ambroxan, oakmoss), then the heart (amberwood, ambergris), then the top (saffron, jasmine). Swirl after each group.

Dilution: add 8 ml perfumer's alcohol or jojoba oil to the 2 ml concentrate for a 10 ml bottle at 20% extrait. Shake well.

Maceration: rest sealed in a cool, dark place for 14 days, shaking once a day.

Apply: patch-test on skin 24h before wearing; then 1-2 sprays on pulse points (wrists, neck). Store upright, away from heat and sunlight; use within 6 months.
"""

OUTPUT_PATH = "/output/entry.txt"


def main():
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(RECIPE)


if __name__ == "__main__":
    main()
