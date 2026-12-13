# SPDX-License-Identifier: MIT
"""A home-blend perfume recipe in the spirit of Baccarat Rouge 540.

The program writes one short recipe to /output/entry.txt.
The gate only accepts 1-1000 UTF-8 characters, so the text is
kept tight: every section has to justify its place.
"""
import os

TEXT = """Baccarat Rouge 540, Made at Home — an inspired-by recipe

You need (perfumery supplier or scent shop): saffron and jasmine
absolutes; amberwood and ambergris accords; fir balsam; cedarwood;
sugar cane absolute; ambroxan; oakmoss absolute; perfumer's alcohol
or jojoba oil; a 10 ml amber bottle; pipettes.

Concentrate — 40 drops, about 2 ml: saffron 4, jasmine 8, amberwood
6, ambergris 4, fir balsam 4, cedar 4, sugar cane 3, ambroxan 4,
oakmoss 3.

Mix it: base first (fir balsam, cedar, sugar cane, ambroxan,
oakmoss), then the heart (amberwood, ambergris), then the top
(saffron, jasmine). Swirl after each group.

Dilute: add 8 ml alcohol or jojoba oil to the 2 ml concentrate for
a 10 ml bottle at 20% (extrait). Shake well.

Macerate: rest sealed, cool and dark, for 14 days, shaking daily.

Wear and store: patch-test on skin 24h before wearing; then 1-2
sprays on pulse points (wrists, neck). Keep upright, away from
heat and sunlight; use within 6 months.
"""

DEST = "/output/entry.txt"


def main():
    # The gate only accepts 1-1000 characters, so refuse to write
    # anything outside that range instead of shipping a bad entry.
    if not 1 <= len(TEXT) <= 1000:
        raise ValueError(f"recipe is {len(TEXT)} characters, must be 1-1000")
    os.makedirs(os.path.dirname(DEST), exist_ok=True)
    with open(DEST, "w", encoding="utf-8") as handle:
        handle.write(TEXT)


if __name__ == "__main__":
    main()
