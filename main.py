"""Write the Santal 33 beginner perfume recipe to /output/entry.txt."""

import os

ENTRY = """Santal 33 at Home: Beginner 100g Batch
Tools: 0.1g scale, glass beaker, amber spray bottle.
Weigh: perfumer's alcohol 76g; sandalwood oil (amyris) 7g; iris butter (orris, 10% dilution) 4g; leather accord 4g; ambrox (ambroxan, 10% dilution) 3g; cedarwood oil 2.5g; cardamom oil 1.5g; violet accord 1g; papyrus accord 1g. Total 100g.
Signature 'base-first ladder': add sandalwood, leather, ambrox, cedar, papyrus to beaker, stir 20 circles. Fold in iris and violet for the powdery heart, cardamom last so its green spice stays bright. Pour alcohol in 3 additions, stirring each time, cap and shake 30 seconds.
Macerate sealed in dark, cool cupboard 14 days; roll bottle 10 turns daily for 7 days, then leave still. Test on a paper strip on days 7 and 14; cure 7 more days if alcohol still bites. Expect creamy sandalwood-iris over dry leather-papyrus.
Patch test first: 1 spray inside elbow, wait 24 hours. Do not use if redness, itching or burning appears. Keep from eyes, flame, children."""


def main() -> None:
    assert 1 <= len(ENTRY) <= 1000, len(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
