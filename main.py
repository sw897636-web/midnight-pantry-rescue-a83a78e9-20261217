import os

CARD = """MIDNIGHT SMOKY CHICKPEA-TOMATO STEW
1 hungry bowl | 12 min | 1 pan + toaster
You need: 400g can chickpeas, drained; 400g can chopped tomatoes; 2 tbsp olive oil; 2 tsp smoked paprika; 1 tsp each cumin, garlic powder, sugar; 1/2 tsp chilli flakes; 3/4 tsp salt; 120ml water; 2 tsp lemon juice; 2 toast slices.
1. Heat oil in a wide pan, medium, 1 min, until shimmering.
2. Stir in paprika, cumin, garlic powder, chilli: 30 sec, brick-red, never brown.
3. Add tomatoes, sugar, salt, water; scrape base, simmer 3 min.
4. Add chickpeas, simmer 5 min; toast bread meanwhile. Halfway, mash 1/4 of the chickpeas on the pan side.
5. Off heat: stir in lemon juice, rest 2 min; add at most 1/4 tsp more salt if flat.
6. Pile onto toast; sauce clings, never pools.
Pro tip: blooming spices in oil unlocks fat-soluble flavour; mashed chickpeas thicken the sauce, no flour or cream needed.
"""

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(CARD)
