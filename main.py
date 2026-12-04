"""Fridge Raid Breakfast: The $5 Student Recipe Contest.

A deterministic, standard-library-only program that writes one complete
10-minute, high-protein student breakfast recipe to /output/entry.txt.

The recipe is fixed text: no input, no network, no randomness, so the
same bytes are produced on every run. It uses only a basic student
fridge (eggs, bread, frozen veg, yogurt), one pan and a hob, costs
about $1.35 a plate, and carries a rough protein figure per serving.
"""

import os

# The recipe, written fresh for this entry: a catchy name, the time and
# cost up front, an ingredient list with amounts for one serving,
# numbered steps in the order they happen, and a protein figure that
# adds up honestly from its parts. Gate: 1 to 1000 characters.
RECIPE = (
    "FRIDGE-RAID SHAKSHUKA TOAST \u2014 10 minutes, one pan, "
    "~$1.35 a plate, 24g protein.\n"
    "\n"
    "Ingredients (1 serving): 2 eggs; 1 slice bread; 100g frozen mixed "
    "veg (peas, sweetcorn, peppers); 2 tbsp Greek yogurt; 1 tsp butter "
    "or oil; salt, pepper and paprika; chilli flakes if you like heat.\n"
    "\n"
    "1. Melt the butter in a pan on medium heat; tip in the frozen veg "
    "and fry 2 minutes until hot and steaming.\n"
    "2. Push the veg to one side, crack in the eggs, season, and "
    "scramble gently for 2 minutes, lifting the pan off the heat for "
    "10 seconds halfway so the eggs stay glossy and never turn "
    "rubbery.\n"
    "3. Toast the bread while the eggs finish; spread it thick with "
    "the yogurt.\n"
    "4. Pile the scramble on the toast, spoon the veg over the top, "
    "and dust with paprika and chilli.\n"
    "\n"
    "Protein ~24g per serving (eggs 12g, yogurt 6g, bread 4g, veg 2g). "
    "One pan to wash, under $5 with change to spare."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    text = RECIPE
    assert 1 <= len(text) <= 1000, f"recipe is {len(text)} chars"
    assert text.strip(), "recipe must not be only whitespace"
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)


if __name__ == "__main__":
    main()
