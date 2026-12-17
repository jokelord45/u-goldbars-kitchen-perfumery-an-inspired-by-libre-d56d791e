"""Kitchen perfumery: an original lavender-orange-blossom-vanilla recipe
in the spirit of Libre, weighed in grams so it can be repeated."""

import os
from dataclasses import dataclass
from pathlib import Path


@dataclass(frozen=True)
class Ingredient:
    name: str
    grams: float
    role: str


# A 100 g eau de parfum batch: bright citrus-lavender opening, a white-flower
# heart, and a warm vanilla-musk base. Fragrance load is 20 g in 80 g alcohol.
FORMULA = [
    Ingredient("perfumer's alcohol (96%)", 80.0, "carrier"),
    Ingredient("lavender essential oil", 5.0, "aromatic heart"),
    Ingredient("bergamot essential oil (FCF)", 3.0, "sparkling top"),
    Ingredient("mandarin essential oil", 2.0, "juicy top"),
    Ingredient("orange blossom absolute, 10% in alcohol", 4.0, "white-flower heart"),
    Ingredient("jasmine sambac absolute, 10% in alcohol", 2.0, "floral heart"),
    Ingredient("vanilla oleoresin, 10% in alcohol", 2.5, "warm base"),
    Ingredient("white musk fragrance oil (phthalate-free)", 1.0, "soft base"),
    Ingredient("cedarwood essential oil", 0.5, "dry woody base"),
]


def render() -> str:
    total = sum(item.grams for item in FORMULA)
    assert abs(total - 100.0) < 1e-9, total
    fragrance = total - FORMULA[0].grams
    assert abs(fragrance - 20.0) < 1e-9, fragrance  # 20% load, as labelled
    lines = [
        "Lavender After Hours — an inspired-by Libre kitchen perfume (100 g batch)",
        "",
        "Weigh into a clean glass bottle, in this order:",
    ]
    lines += [f"- {i.name}: {i.grams:g} g ({i.role})" for i in FORMULA]
    lines += [
        f"Total: {total:g} g (20% fragrance load).",
        "",
        "Method: add the absolutes and oils to the alcohol, swirl gently until",
        "clear, cap tightly, and macerate in a cool dark cupboard for 14 days,",
        "shaking once a day for the first week. Rest 48 hours, then decant into",
        "a spray bottle, leaving any sediment behind.",
        "",
        "Safety: this is an original interpretation, not the branded formula.",
        "Patch test on the inner elbow and wait 24 hours before wearing; stop if",
        "irritation occurs. Keep away from eyes, flames, children and pets, and",
        "check each oil supplier's IFRA limits for leave-on products before use.",
    ]
    return "\n".join(lines)


def main() -> None:
    recipe = render()
    lowered = recipe.lower()
    for required in ("lavender", "orange blossom", "vanilla", "100 g",
                     "macerate", "14 days", "patch test"):
        assert required in lowered, required
    destination = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    destination.mkdir(parents=True, exist_ok=True)
    outfile = destination / "entry.txt"
    outfile.write_text(recipe + "\n", encoding="utf-8")
    os.chmod(outfile, 0o644)
    print(recipe)
    print(f"\nchars={len(recipe)} mode={oct(outfile.stat().st_mode & 0o777)}")


if __name__ == "__main__":
    main()
