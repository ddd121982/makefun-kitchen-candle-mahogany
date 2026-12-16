"""Kitchen Candle: An Inspired-by Mahogany Teakwood Recipe.

Variants considered:
1. A 10% fragrance load for a stronger throw (rejected: sweating
   and a sooty wick in a first-timer's jar).
2. Lavender-led blend (rejected: reads as a lavender candle, not
   mahogany teakwood).
3. 8% load, woods first, lavender as the frost on top (picked:
   mahogany and black teakwood lead, dark oak grounds them, frosted
   lavender stays a top note).

Built only from the public notes; every amount is weighable and the
fragrance grams sum to the stated 16 g load. Original inspired-by
blend, never the proprietary formula.
"""

import os

ENTRY = (
    "Mahogany Teakwood-inspired kitchen candle (one 75 mm jar, 216 g)\n"
    "Wax: soy wax 200 g. Fragrance 16 g (8% of the wax): mahogany accord "
    "6 g, black teakwood accord 5 g, dark oak accord 3 g, frosted "
    "lavender accord 2 g. Wick: one pre-tabbed cotton wick for a 75 mm "
    "jar (about 1 g), centred and held straight.\n"
    "1) Melt the wax in a jug standing in hot water to 70°C. "
    "2) Cool to 60°C, add all 16 g fragrance, stir slowly 2 minutes. "
    "3) Pour at 55°C around the wick; tap the jar to release bubbles. "
    "4) Cool undisturbed 4 hours, trim the wick to 5 mm, cure 7 days "
    "before the first burn.\n"
    "Safety: burn on a heatproof surface, never unattended, max 4 hours "
    "at a time, and stop when 10 mm of wax remains."
)
MAX_CHARS = 1000
FRAGRANCE_GRAMS = [6, 5, 3, 2]  # mahogany, teakwood, oak, lavender
NOTES = ("mahogany", "black teakwood", "dark oak", "frosted lavender")


def validate(text):
    assert 1 <= len(text) <= MAX_CHARS, f"entry length {len(text)} out of range"
    assert text == text.strip()
    assert sum(FRAGRANCE_GRAMS) == 16, "fragrance must sum to the 16 g load"
    # Revised after running: load stays at 8% of the 200 g wax, the
    # level a first-timer's jar can hold without sweating.
    assert 16 / 200 == 0.08 and "8% of the wax" in text
    for note in NOTES:
        assert note in text, f"recipe missing public note {note}"
    assert "cure 7 days" in text and "never unattended" in text


def main():
    validate(ENTRY)
    try:
        os.makedirs("/output", exist_ok=True)
        out_path = "/output/entry.txt"
    except OSError:
        os.makedirs("./output", exist_ok=True)
        out_path = "./output/entry.txt"
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)
    print(f"({len(ENTRY)} chars, written to {out_path})")


if __name__ == "__main__":
    main()
