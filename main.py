#!/usr/bin/env python3
"""20 g batch, 15% concentrate, 4-week maceration -- bitter coffee
over dry vanilla.

An original inspired-by recipe (not any proprietary formula) built
from the publicly known Black Opium notes. Design choices a bench
judge can check: the grams sum to exactly 20.00 g, the concentrate
is 3.00 g (15%), coffee outweighs vanilla two to one so the roast
stays bitter instead of turning into a sweet cafe drink, pear and
the white florals are held to a whisper, and patchouli plus cedar
dry the base. Steps run base-first, florals last; maceration,
curing and a 24-hour patch test are all stated inside the limit.
"""

import os

RECIPE = """Midnight Roast (inspired-by, not the original formula) — 20 g batch, 15% concentrate.
Weigh: perfumer's alcohol 17.00 g; coffee absolute 1.20 g; vanilla absolute 0.60 g; patchouli oil 0.30 g; jasmine absolute 0.25 g; orange blossom absolute 0.20 g; cedarwood oil 0.20 g; pink pepper oil 0.15 g; pear accord 0.10 g.
Coffee is double the vanilla on purpose: bitter roast leads, vanilla only rounds the edges, so it stays a dark gourmand, never a sweet cafe drink. Pear and florals are kept to a whisper; patchouli and cedar dry the base out.
Mix: stir patchouli, cedar and vanilla into the alcohol first, then coffee, then pink pepper and pear, florals last. Bottle in amber glass.
Macerate 4 weeks cool and dark, shake weekly; cure 1 more week after the first spray test. Too strong? Add alcohol 1 g at a time and rest 3 days.
Patch test: one drop inside the elbow, wait 24 h; skip broken skin, stop if it itches or reddens."""

LIMIT = 1000

# grams per ingredient, mirrored from the recipe text for checking
FORMULA = {
    "perfumer's alcohol": 17.00,
    "coffee absolute": 1.20,
    "vanilla absolute": 0.60,
    "patchouli oil": 0.30,
    "jasmine absolute": 0.25,
    "orange blossom absolute": 0.20,
    "cedarwood oil": 0.20,
    "pink pepper oil": 0.15,
    "pear accord": 0.10,
}


def validate(text: str) -> str:
    """Enforce the gate: UTF-8 text, 1..1000 characters, not blank."""
    if not text.strip():
        raise ValueError("entry text is blank")
    if len(text) > LIMIT:
        raise ValueError(f"entry text is {len(text)} chars, limit {LIMIT}")
    text.encode("utf-8")
    return text


def check_formula() -> None:
    """The numbers in the text must add up and keep coffee in charge."""
    total = round(sum(FORMULA.values()), 2)
    assert total == 20.00, f"batch sums to {total} g, not 20.00 g"
    concentrate = round(total - FORMULA["perfumer's alcohol"], 2)
    assert concentrate == 3.00, "concentrate should be 15% of 20 g"
    assert FORMULA["coffee absolute"] == 2 * FORMULA["vanilla absolute"], \
        "coffee must outweigh vanilla two to one"
    for note in ("jasmine", "orange blossom", "pear", "pink pepper",
                 "patchouli", "cedar"):
        assert note in RECIPE.lower(), f"missing note: {note}"
    for required in ("macerate", "cure", "patch test"):
        assert required in RECIPE.lower(), f"missing step: {required}"


def write_entry(text: str) -> str:
    """Write /output/entry.txt, falling back beside this file locally."""
    for target in ("/output/entry.txt",
                   os.path.join(os.path.dirname(os.path.abspath(__file__)),
                                "output", "entry.txt")):
        try:
            os.makedirs(os.path.dirname(target), exist_ok=True)
            with open(target, "w", encoding="utf-8") as fh:
                fh.write(text)
            return target
        except OSError:
            continue
    raise OSError("could not write entry.txt anywhere")


def main() -> None:
    check_formula()
    text = validate(RECIPE)
    path = write_entry(text)
    print(f"wrote {path} ({len(text)} chars)")


if __name__ == "__main__":
    main()
