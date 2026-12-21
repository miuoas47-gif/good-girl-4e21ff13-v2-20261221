#!/usr/bin/env python3
"""Write a short inspired-by kitchen perfumery recipe to entry.txt."""
import os
from pathlib import Path

RECIPE = """Good Girl-inspired perfume: 30.00 g batch, 15% scent (4.50 g).
Use cosmetic/food-grade extracts/absolutes for these 7 notes only.
Top: almond extract 0.15 g; coffee extract/absolute 0.55 g.
Heart: tuberose absolute 1.05 g; jasmine sambac absolute 0.75 g.
Base: tonka bean extract/absolute 0.75 g; cacao extract/absolute 0.40 g;
vanilla extract/absolute 0.85 g.
Carrier (not a note): perfumer's alcohol 25.50 g.
Balance: light almond avoids marzipan; coffee gives roasted bite;
tuberose leads the floral heart; tonka/cacao/vanilla dry down creamy.
Method: On a 0.01 g scale weigh base, heart, then top into clean glass;
stir. Add alcohol in 3 additions, stirring each time. Bottle dark;
label date/ingredients.
Macerate/cure 4 weeks cool/dark: shake daily week 1, then weekly. Rest
2 days, blotter-test; coffee-filter sediment into a clean bottle.
Safety: Patch-test inside elbow 24 h; stop if red/itchy/burning. Keep
from eyes, broken skin, flame, children. Never ingest. Inspired-by only.
"""


def main() -> None:
    if not 1 <= len(RECIPE) <= 1000:
        raise ValueError(f"recipe length {len(RECIPE)} outside 1-1000 chars")
    if not RECIPE.endswith("\n"):
        raise ValueError("recipe must end with a newline")
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(RECIPE, encoding="utf-8")


if __name__ == "__main__":
    main()
