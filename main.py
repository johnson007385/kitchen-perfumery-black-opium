"""Write a beginner DIY perfume recipe inspired by Black Opium's public notes.

Deterministic, standard library only: no randomness, no clock, no network.
The recipe is a 30.0 g batch at 18% fragrance concentration
(5.4 g fragrance materials + 24.6 g perfumer's alcohol).
"""

import os

ENTRY = """Coffee-Vanilla Night: Inspired by Black Opium (30 g batch, ~35 ml)
Fragrance oils/absolutes (5.4 g = 18%):
Top: pear accord 0.4 g, pink pepper oil 0.2 g, orange blossom absolute 0.4 g
Heart: black coffee absolute 1.0 g, jasmine absolute 0.5 g
Base: vanilla oleoresin 1.6 g, patchouli oil 0.7 g, cedarwood oil 0.6 g
Carrier: perfumer's alcohol (96% ethanol) 24.6 g. Total 30.0 g.
1. Weigh each fragrance material (0.1 g scale) into a clean glass bottle; warm vanilla/coffee jars in hand-hot water if thick.
2. Add alcohol, cap, shake 1 minute until dissolved.
3. Macerate/cure 3 weeks in a cool dark cupboard; shake gently every few days. Rest 2 more days, then filter if cloudy into a spray bottle.
4. Label with name and date. Spray lightly; coffee-vanilla leads, white flowers soften, patchouli-cedar lasts.
Safety: patch-test 1 spray on inner elbow, wait 24 h; stop if red/itchy. Keep from eyes, broken skin, children and flames; do not drink. Check supplier skin-use limits first."""


def main() -> None:
    assert 1 <= len(ENTRY) <= 1000, len(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
