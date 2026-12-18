"""Midnight Pantry Rescue recipe card entry.

Writes one structured recipe card to /output/entry.txt. The dish is a
red lentil dal finished with a sizzling garlic-cumin oil: a one-pot
pantry rescue built on tempering spices in hot fat, not on another
noodle bowl. Red lentils need no soaking and collapse into a thick,
spoonable dal in about twelve minutes, which suits a tired cook.
"""

import os

CARD = """Midnight Red Lentil Dal, Sizzling Garlic Oil
Serves 1: 12 minutes, one pot, no soaking.
Need: 90g red lentils, 270ml water (1:3), 1/2 tsp turmeric, 3/4 tsp salt,
1 tbsp oil, 2 garlic cloves sliced, 1 tsp cumin seeds, 1/2 tsp chilli
flakes, 2 tsp lemon juice (or 1 tsp vinegar).
1. Rinse lentils 20 seconds, drain, pot with water and turmeric. Boil,
skim foam, simmer low 10 minutes, stir at minute 5, till slumped thick.
2. Add salt; simmer 2 minutes, till a spoon dragged
across the base leaves a slowly closing trail. Thick: 30ml hot water.
Thin: boil 1 minute uncovered.
3. Heat oil, medium, till shimmering. Cumin 15 seconds, till nutty; garlic
and chilli in, swirl 30-45 seconds to pale gold, never brown.
4. Pour sizzling oil over, stir in lemon, rest 1 minute. Bowl it, or
spoon over rice or toast.
Pro tip: bloom spices in fat last. Hot oil carries cumin and garlic
through every spoonful; boiled-in spices taste dusty.
"""

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(CARD)

if __name__ == "__main__":
    main()
