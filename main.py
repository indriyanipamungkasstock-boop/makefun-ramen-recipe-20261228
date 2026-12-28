#!/usr/bin/env python3
"""One-Line Recipe for the Perfect Bowl of Ramen.

Writes a single-line, cookable ramen recipe (<=200 characters) to
/output/entry.txt. The recipe covers broth, noodles and timing,
seasoning, toppings, and one memorable trick.
"""

import os

RECIPE = (
    "Simmer chicken stock with ginger, garlic and miso 20 minutes, "
    "boil fresh ramen noodles 2 minutes, season with soy and sesame "
    "oil, top with soft egg, chashu, spring onions, finish with "
    "chilli crisp."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    text = RECIPE.strip()
    assert 1 <= len(text) <= 200, f"recipe is {len(text)} chars, must be 1-200"
    assert "\n" not in text, "recipe must be a single line"
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
