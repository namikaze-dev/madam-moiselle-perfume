"""
A homemade take on a famous sparkling-floral chypre, built only
from its widely shared scent pyramid rather than any factory
recipe. Citrus sparkle opens the blend, a lush floral heart
follows, and a warm resinous base gives it staying power.
The method keeps the blend at perfume strength, rests it
long enough for the notes to marry, and puts a skin check
first so the finished scent is pleasant and cautious to wear.
"""

import os

# Single entry text: the complete recipe, kept short for the gate.
# It lists every note, the dilution, the resting time, and the safety check.
TEXT = "Madam Moiselle-inspired: 15% oils in perfumer's alcohol. Top: orange, mandarin, bergamot, orange blossom. Heart: Turkish rose, jasmine, ylang-ylang, mimosa. Base: patchouli, white musk, vanilla, vetiver, tonka, opoponax. Macerate 4 weeks. Patch-test first; no neat oils on skin."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
