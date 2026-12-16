"""Kitchen Perfumery entry: inspired-by Bleu de Chanel DIY perfume recipe.

Writes the recipe text to /output/entry.txt (make.fun entry format).
An original inspired-by blend from the public notes only; not the
original Chanel formula.
"""

import os

ENTRY = """Blue Hour — a 30 g inspired-by Bleu de Chanel kitchen perfume (an original blend, not the original formula).

Weigh 24.0 g perfumer's alcohol into a clean glass spray bottle.
Top: lemon 1.2 g, mint 0.3 g.
Heart: grapefruit 1.0 g, ginger 0.5 g.
Base: cedarwood 1.4 g, sandalwood 1.1 g, incense 0.5 g.
Fragrance oils total 6.0 g (20% of the bottle; top/heart/base = 25/25/50).

Add the base oils to the alcohol first, then the heart, then the top, and swirl gently until clear. Cap it, label it with the date, and macerate 14 days in a cool, dark cupboard, swirling every 2-3 days. Rest 2 more days, then spray.

Patch test first: dab one spray on your inner elbow, wait 24 hours, and do not use it if redness or itching appears.
"""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
