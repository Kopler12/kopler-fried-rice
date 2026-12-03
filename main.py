"""Write the Golden Salted-Egg & Brown-Butter Fried Rice recipe to /output/entry.txt.

No network, no file reads outside this repo: the recipe text lives in this file.
"""

import os

RECIPE = """GOLDEN SALTED-EGG & BROWN-BUTTER FRIED RICE (serves 2)

SAUCE: 1 tbsp soy, 1 tbsp kecap manis, 1 tsp fish sauce, 1 tsp chilli crisp, 1 tsp sesame oil. PROTEIN: 150g chicken thigh, diced. VEG: 1/2 cup peas, 1/2 cup diced carrot. EGG: 2 eggs, 1 mashed salted yolk. AROMATICS: 3 garlic cloves, 2 spring onions, 1 tsp ginger. RICE: 2 cups cold day-old rice.

1. Brown 30g butter, 2 min, nutty. 2. Fry chicken on high, 3 min; set aside. 3. Scramble eggs, medium-high, 1 min; set aside. 4. Fry garlic, ginger, onion whites, high, 30 sec. 5. Add rice, press flat, 2 min, char, toss. 6. Add sauce, mash in yolk, toss 2 min, glossy. 7. Return chicken, egg, peas, carrot; 1 min. 8. Off heat, top with chilli crisp, shallots.

VARIATIONS: (1) Prawns for chicken, plus lime. (2) 1 tbsp miso for the yolk, plus sweetcorn.

TIPS: (1) Cold day-old rice only — warm rice steams, clumps. (2) Small batches keep the wok hot; grains fry, not steam. (3) Let rice sit for smoky char, then toss; never sauce a cold pan."""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(RECIPE)


if __name__ == "__main__":
    main()
