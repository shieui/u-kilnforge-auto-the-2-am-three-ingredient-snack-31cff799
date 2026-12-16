"""A three-ingredient 2 a.m. snack: kimchi grilled cheese.

Exactly three ingredients, kept in a list the code counts, because
a fourth ingredient (butter, oil, a sauce) would break the brief.
The cheese fat toasts the bread, so the pan needs nothing added.
"""

import os

INGREDIENTS = [
    "2 slices of bread",
    "60 g grated cheddar",
    "3 tablespoons kimchi, squeezed dry",
]
STEPS = [
    "Pile the cheddar and kimchi between the bread and press firmly.",
    "Toast in a dry nonstick pan over medium heat, 2 minutes per side, "
    "pressing with a spatula until deep golden and oozing.",
    "Rest 1 minute, cut diagonally, eat over the sink like it is 2 a.m.",
]


def recipe() -> str:
    if len(INGREDIENTS) != 3:
        raise ValueError("the snack must use exactly three ingredients")
    text = (
        "Kimchi Grilled Cheese (2 a.m., three ingredients): "
        + "; ".join(INGREDIENTS)
        + ". "
        + " ".join(STEPS)
        + " Salty, spicy, crunchy, molten: the fridge raid that tastes planned."
    )
    if len(text) > 600:
        raise ValueError(f"recipe is {len(text)} characters, over the 600 gate")
    # No stealth fourth ingredient may sneak into the steps: the
    # pan stays dry and the cheese does the toasting.
    for extra in ("butter", "oil", "mayonnaise", "honey", "sauce"):
        if extra in text.lower():
            raise ValueError(f"stealth extra ingredient in the recipe: {extra}")
    for anchor in ("2 a.m.", "three ingredients", "2 minutes per side"):
        if anchor not in text:
            raise ValueError(f"recipe is missing: {anchor}")
    return text


def serve(text: str) -> None:
    target = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    folder = os.path.dirname(target)
    if folder:
        os.makedirs(folder, exist_ok=True)
    staging = target + ".tmp"
    with open(staging, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text + "\n")
    os.chmod(staging, 0o644)
    os.replace(staging, target)


if __name__ == "__main__":
    serve(recipe())
