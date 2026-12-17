"""Kitchen Perfumery: an original Libre-inspired recipe in one small file.

Blend logic, following Libre's public note structure without copying any
formula: a bright lavender-citrus top (lavender, mandarin, blackcurrant
bud, petitgrain), a white-floral heart where lavender absolute bridges
into orange blossom and jasmine, and a warm, skin-like base of musk,
vanilla, cedarwood, and a trace of ambergris tincture. Everything is
weighed in grams for a single 10 g bottle: 7.80 g perfumer's alcohol
carries 2.20 g of aromatics (about 22%, extrait strength), so the
recipe is reproducible on a 0.01 g kitchen scale. The program writes
the recipe to entry.txt inside the bounty's 800-character gate.
"""

import os
from pathlib import Path

ENTRY = """Libre-inspired, original kitchen blend — makes one 10 g bottle.
Weigh into a clean glass vial (0.01 g scale): perfumer's alcohol 7.80 g.
Top: lavender oil 0.30 g, mandarin oil 0.25 g, blackcurrant bud absolute 0.10 g, petitgrain oil 0.15 g.
Heart: lavender absolute 0.20 g, orange blossom absolute 0.35 g, jasmine absolute 0.25 g.
Base: musk (galaxolide) 0.25 g, vanilla absolute 0.20 g, cedarwood oil 0.10 g, ambergris tincture 0.05 g.
Swirl 30 seconds until clear, cap, rest dark 7 days, swirling daily; rest 2 more days, then pour into a 10 ml spray bottle. Bright citrus-lavender opens, white flowers glow, warm musk-vanilla stays.
Safety: patch-test one spray on inner elbow; wait 24 hours before wearing."""


# Ingredient amounts in grams, in the order they appear in ENTRY.
# The 0.01 g scale mentioned in the text is equipment, not an ingredient,
# so it is deliberately not listed here.
INGREDIENT_GRAMS = (
    7.80,  # perfumer's alcohol
    0.30,  # lavender oil
    0.25,  # mandarin oil
    0.10,  # blackcurrant bud absolute
    0.15,  # petitgrain oil
    0.20,  # lavender absolute
    0.35,  # orange blossom absolute
    0.25,  # jasmine absolute
    0.25,  # musk (galaxolide)
    0.20,  # vanilla absolute
    0.10,  # cedarwood oil
    0.05,  # ambergris tincture
)


def main() -> None:
    text = ENTRY
    # Self-checks before writing: UTF-8 encodable, non-blank, within gate.
    encoded = text.encode("utf-8")
    assert text.strip(), "entry text must not be blank"
    assert 1 <= len(text) <= 800, f"entry must be 1-800 chars, got {len(text)}"
    assert encoded.decode("utf-8") == text
    # The recipe must actually make the 10 g bottle it promises: every
    # listed amount must appear verbatim in the entry text, and the
    # amounts must sum to exactly 10.00 g.
    for grams in INGREDIENT_GRAMS:
        assert f"{grams:.2f} g" in text, f"amount {grams:.2f} g missing from entry"
    total = round(sum(INGREDIENT_GRAMS), 2)
    assert total == 10.00, f"ingredient amounts must sum to 10.00 g, got {total:.2f} g"

    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / "entry.txt"
    out_path.write_bytes(encoded)
    print(f"Wrote {out_path} ({len(text)} chars, {len(encoded)} UTF-8 bytes)")


if __name__ == "__main__":
    main()
