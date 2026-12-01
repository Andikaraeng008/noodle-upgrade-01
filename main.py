"""Write one upgraded instant-noodle recipe to /output/entry.txt.

One pack, one bowl: the hot noodles cook a beaten egg into a silky
carbonara-style sauce, with crisp spam, lime, chilli crisp and kerupuk.
"""

import os

RECIPE = (
    "Midnight Carbonara Indomie, one pack Indomie Mi Goreng (85 g).\n"
    "Broth boost: 2 tbsp hot noodle water, sauce sachet, 1 tsp soy sauce, 1 tsp lime juice.\n"
    "Protein: 50 g spam, diced. Veg: 2 spring onions, 30 g bean sprouts. Egg: 1 large. Toppings: 1 tbsp fried shallots, 1 tsp chilli crisp, 1 crushed kerupuk (prawn cracker).\n"
    "1. Boil 500 ml water, cook noodles 2 min 30 sec on high, save 2 tbsp noodle water, drain.\n"
    "2. Fry spam 2 min on medium-high until crisp. Set aside.\n"
    "3. Beat the egg with the seasoning powder and the broth boost.\n"
    "4. Tip the hot noodles into the egg bowl and toss 30 sec off heat until silky.\n"
    "5. Top with spam, onions, sprouts, shallots, chilli crisp and kerupuk. Eat in 5 minutes.\n"
    "Variations: Veggie, swap spam for 60 g fried tofu, add 1 tsp sesame oil. Breakfast, use 2 rashers of bacon and black pepper.\n"
    "Tips: keep the egg off the heat or it scrambles. Eat fast, the noodles drink the sauce and go soggy. Taste before salting, the sachet paid its rent."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(RECIPE)


if __name__ == "__main__":
    main()
