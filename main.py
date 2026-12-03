#!/usr/bin/env python3
"""Salted-Egg Brown-Butter Fried Rice (round 2 rebuild).

Writes the recipe text to /output/entry.txt (MAKEFUN_OUTPUT_DIR if set,
else OUTPUT_DIR, else /output). Stdlib only; deterministic.
"""

import os

ENTRY = (
    "Salted-Egg Brown-Butter Fried Rice, 3 cups day-old jasmine rice, 2 "
    "salted duck egg yolks, 40g butter, 10 curry leaves, 2 eggs, 100g "
    "prawns, 3 garlic cloves, 2 spring onions, 1 tsp chilli flakes, 1 tsp "
    "fish sauce, 1 lime. Sauce: mash the yolks with 1 tbsp hot water and "
    "the fish sauce into a golden paste. Melt butter on medium 2 min until "
    "nutty brown, fry curry leaves 20 s until crisp, lift out. Fry garlic "
    "30 s on high, add prawns 2 min until pink. Push aside, scramble the "
    "eggs 30 s. Add rice, press flat, fry 2 min undisturbed on high until "
    "crisp, toss 1 min. Off the heat, stir in the salted-egg paste, toss 1 "
    "min until every grain turns gold. Fold in curry leaves, spring onions, "
    "chilli flakes, squeeze lime over. Serve: rich, salty, fragrant, every "
    "grain coated gold. Variations: swap prawns for chicken or tofu; add "
    "sweetcorn for sweetness. Tips: day-old rice, cold from the fridge; "
    "brown the butter, never burn it; keep the wok very hot so the rice "
    "fries, never steams."
)


def main() -> None:
    out_dir = (
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("OUTPUT_DIR")
        or "/output"
    )
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
