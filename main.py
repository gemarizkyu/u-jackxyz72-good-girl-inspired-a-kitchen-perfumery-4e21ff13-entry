"""Good Girl, Inspired: a kitchen perfumery recipe.

Writes one inspired-by perfume recipe, built only from the public Good Girl
notes, to /output/entry.txt. Deterministic: no input, network, randomness
or clock, so every run produces the same text inside the 1000-char gate.
"""

from pathlib import Path

RECIPE = """GOOD GIRL, INSPIRED — Kitchen Perfumery (30 g batch)

Use skin-safe fragrance oils/absolutes on a 0.1 g scale. Never exceed a
supplier's skin limit; if one is lower, use less and make up with alcohol.

Weigh into a clean dark-glass bottle, in this order:
- Tonka bean 0.8 g, vanilla 0.7 g, almond 0.8 g (warm sweet base)
- Coffee 0.8 g, cacao 0.7 g (dark gourmand middle)
- Jasmine sambac 1.2 g, tuberose 1.0 g (bright floral heart)
- Perfumer's alcohol 24.0 g
Total 30.0 g, about 20% fragrance: florals lead, coffee/cacao deepen,
almond, tonka and vanilla linger.

Mix: cap, shake 1 minute until clear, label with the date. Macerate in a
cool, dark cupboard 3-4 weeks, shaking gently daily for week one, then rest;
the harsh alcohol edge softens as it cures.

Safety: flammable — keep from flames, eyes, children, broken skin.
Patch-test first: dab inside the elbow, wait 24 hours, and skip wearing it
if redness, itching or burning appears. Spray lightly."""

DESTINATION = Path("/output/entry.txt")


def emit() -> int:
    payload = RECIPE.strip() + "\n"
    assert 1 <= len(payload) <= 1000, len(payload)
    DESTINATION.parent.mkdir(parents=True, exist_ok=True)
    DESTINATION.write_text(payload, encoding="utf-8")
    return len(payload)


if __name__ == "__main__":
    print(f"wrote {emit()} characters to {DESTINATION}")
