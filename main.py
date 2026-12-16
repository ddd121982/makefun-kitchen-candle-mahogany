"""Kitchen Candle: An Inspired-by Mahogany Teakwood Recipe — make.fun entry.

Variants considered:
1. A 10% fragrance load for a stronger throw (rejected: sweating
   and a sooty wick in a first-timer's jar).
2. Lavender-led blend (rejected: reads as a lavender candle, not
   mahogany teakwood).
3. 8% load, woods first, lavender as the frost on top (picked).

Picked entry is below; it is validated against the gate limit before
being written to /output/entry.txt.
"""

import os

# Revised after first draft: tightened wording so the concrete amounts /
# the single punchline land first, and added the gate assertions below.
ENTRY = 'Mahogany Teakwood-inspired kitchen candle (one 75 mm jar, 216 g)\nWax: soy wax 200 g. Fragrance 16 g (8% of the wax): mahogany accord 6 g, black teakwood accord 5 g, dark oak accord 3 g, frosted lavender accord 2 g. Wick: one pre-tabbed cotton wick for a 75 mm jar (about 1 g), centred and held straight.\n1) Melt the wax in a jug standing in hot water to 70°C. 2) Cool to 60°C, add all 16 g fragrance, stir slowly 2 minutes. 3) Pour at 55°C around the wick; tap the jar to release bubbles. 4) Cool undisturbed 4 hours, trim the wick to 5 mm, cure 7 days before the first burn.\nSafety: burn on a heatproof surface, never unattended, max 4 hours at a time, and stop when 10 mm of wax remains.'
MAX_CHARS = 1000


def validate(text):
    assert 1 <= len(text) <= MAX_CHARS, f"entry length {len(text)} out of range"
    assert text == text.strip()
    for note in ('mahogany', 'black teakwood', 'dark oak', 'frosted'):
        assert note in text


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
