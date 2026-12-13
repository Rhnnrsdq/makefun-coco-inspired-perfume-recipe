import os

TEXT = """She wears it to the bakery at 7 a.m. and leaves smelling better than the croissants.
You need: a 10 ml glass dropper bottle and 8 ml perfumer's alcohol (or 100-proof vodka) as the carrier.
Top: 4 drops Sicilian sweet orange, 3 drops bergamot (bergapten-free).
Heart: 3 drops May rose (rose de mai, jojoba-diluted), 2 drops jasmine, 1 drop lychee fragrance oil.
Base: 3 drops patchouli, 1 drop vetiver, 2 drops vanilla CO2, 3 drops white musk.
Order: base first, then heart, then top, into the empty bottle; swirl, add the alcohol, cap, shake 30 seconds.
Rest 2-4 weeks in a dark cupboard, shaking every few days.
Tip: patch-test on your inner wrist first, and label the bottle with today's drop count."""


def main():
    out_dir = os.environ.get("ENTRY_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")


if __name__ == "__main__":
    main()
