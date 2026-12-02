"""Entry for the make.fun bounty 'Pitch the 1 kg High-Protein Pizza'.

Writes one short pitch (1-600 characters) to /output/entry.txt.
The pitch names concrete ingredients and amounts that add up to
exactly 1,000 g, with a believable protein total.
"""

import os

PITCH = (
    "One full kilo of pizza, roughly 140 g of protein, zero sad diet food. "
    "The crust: 300 g strong flour kneaded with 150 g Greek yogurt, "
    "blistered in the hottest home oven you own. On top: 120 g tomato "
    "sauce, 180 g mozzarella, 150 g chicken breast strips, 60 g turkey "
    "pepperoni and 40 g parmesan snow. That is the whole 1,000 g, and "
    "every gram earns its place. It slices and tastes like a proper "
    "Friday-night pizza, yet keeps you full like a gym meal. Bake it "
    "tonight: one tray, shop-bought everything, 12 minutes."
)


def main() -> None:
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
    except OSError:
        out_dir = "output"
        os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(PITCH)


if __name__ == "__main__":
    main()
