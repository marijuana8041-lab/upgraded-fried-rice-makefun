#!/usr/bin/env python3
"""Entry for make.fun: The Seriously Upgraded Fried Rice Recipe.

Writes our complete upgraded fried rice recipe to /output/entry.txt.
Standard library only, fully deterministic: the same recipe is
produced on every run, with no randomness or I/O beyond the output
file itself.
"""

import os

ENTRY = (
    "Seriously Upgraded Fried Rice: day-old rice, 2 eggs, 200 g chicken "
    "thigh, 1 cup mixed veg, 3 garlic cloves, 2 spring onions. Sauce: "
    "2 tbsp soy, 1 tbsp oyster sauce, 1 tsp sesame oil, 1 tsp sugar. "
    "Sear chicken on high heat 4 minutes, set aside. Scramble eggs "
    "1 minute, set aside. Fry garlic and white spring-onion parts "
    "30 seconds, add rice, press flat and crisp 2 minutes. Pour sauce "
    "around the pan edges, toss 2 minutes, fold in chicken, egg, veg "
    "and green tops. Variations: swap chicken for prawns with chilli, "
    "or go vegetarian with tofu and mushrooms. Tips: day-old rice only "
    "— fresh rice steams, never fries; the wok must be smoking hot; "
    "sauce around the edges, never on top."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
