"""make.fun entry: The Seriously Upgraded Fried Rice Recipe.

Writes a single line of text (at most 1000 characters) to
/output/entry.txt. Deterministic, standard library only, no network access.
"""

import os
from pathlib import Path

ENTRY = 'Seriously Upgraded Fried Rice: day-old rice, 2 eggs, 200 g chicken thigh, 1 cup mixed veg, 3 garlic cloves, 2 spring onions. Sauce: 2 tbsp soy, 1 tbsp oyster sauce, 1 tsp sesame oil, 1 tsp sugar. Sear chicken on high heat 4 minutes, set aside. Scramble eggs 1 minute, set aside. Fry garlic and white spring-onion parts 30 seconds, add rice, press flat and crisp 2 minutes. Pour sauce around the pan edges, toss 2 minutes, fold in chicken, egg, veg and green tops. Variations: swap chicken for prawns with chilli, or go vegetarian with tofu and mushrooms. Tips: day-old rice only — fresh rice steams, never fries; the wok must be smoking hot; sauce around the edges, never on top.'

MAX_CHARS = 1000


def main() -> None:
    line = ENTRY
    assert line and line.strip(), "entry must not be empty"
    assert "\n" not in line, "entry must be a single line"
    assert len(line) <= MAX_CHARS, (
        f"entry is {len(line)} chars, over the {MAX_CHARS} limit"
    )
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(line, encoding="utf-8")


if __name__ == "__main__":
    main()
