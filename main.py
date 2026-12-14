#!/usr/bin/env python3
"""Write the Coco Mademoiselle copycat perfume entry text.

The recipe is kept as a module-level constant, separate from the
file-writing logic in ``main()``, so the entry text can be validated
(length limit) before anything is written to disk.
"""
import os
from pathlib import Path

# Hard character limit imposed by the bounty kit.
MAX_ENTRY_CHARS: int = 800

RECIPE: str = """Quiet Desk (inspired by Coco Mademoiselle, not the original)
30 g batch, 12% spray: 3.60 g oils + 26.40 g perfumer's alcohol. Weigh on a 0.01 g scale into dark glass.
Base: patchouli 0.30, white musk 0.25, vanilla 0.12, vetiver 0.08. Heart: May rose 0.70, jasmine 0.40, lychee 0.25. Top: bergamot FCF 0.90, Sicilian orange 0.60. Add alcohol last, cap, shake 30 s.
Macerate dark/cool 14 days, shake daily week 1. Blotter: day 1 sharp citrus is normal; day 7 rose sits over patchouli; day 14 wear one spray under your shirt — if a desk-mate can name it, rest a week more.
Office rule: one spray, chest only, never neck/wrists before meetings.
Safety: patch-test inner elbow 24 h; FCF bergamot avoids sun sensitivity; follow supplier IFRA limits; flammable, keep from flame/eyes."""


def validate_recipe(recipe: str) -> str:
    """Return ``recipe`` unchanged if it satisfies the kit constraints."""
    assert recipe.strip(), "recipe must not be empty"
    assert len(recipe) <= MAX_ENTRY_CHARS, (
        f"recipe is {len(recipe)} chars, limit is {MAX_ENTRY_CHARS}"
    )
    return recipe


def write_entry(recipe: str, output_path: Path) -> None:
    """Write the validated recipe text to ``output_path`` as UTF-8."""
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(validate_recipe(recipe), encoding="utf-8")


def main() -> None:
    output_path = Path(os.environ.get("OUTPUT_PATH", "/output/entry.txt"))
    write_entry(RECIPE, output_path)


if __name__ == "__main__":
    main()
