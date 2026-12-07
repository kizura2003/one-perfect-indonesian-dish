"""One Perfect Dish: Soto Ayam Lamongan, written to /output/entry.txt."""

import os

RECIPE = """SOTO AYAM LAMONGAN (serves 4, 50 min)
East Java's golden turmeric broth, shredded chicken, garlicky koya melting in.

600g bone-in chicken thighs; 1.5L water; 3 tbsp oil; 2 lemongrass, bruised; 4cm galangal; 5 kaffir lime leaves; 2 daun salam; 2 tsp salt; 1 tsp sugar.
Paste: 8 shallots, 5 garlic, 3cm turmeric, 2cm ginger, 3 candlenuts, 1 tsp coriander, 1/2 tsp white pepper.
Serve: 100g glass noodles (soak 10 min); 200g shredded cabbage (blanch 30 sec); 4 boiled eggs; fried shallots; lime; sambal.
Koya: 50g prawn crackers + 2 garlic, fried golden, ground coarse.

1. Simmer chicken in water 25 min, skim. Shred meat; discard bones, keep broth hot.
2. Blend paste with 3 tbsp broth; fry in oil, medium heat, 5 min until dark, fragrant, oil glistening (no raw bite).
3. Add lemongrass, galangal, leaves; fry 1 min. Add broth + chicken, simmer 10 min; season.
4. Bowl noodles, cabbage, chicken, egg; ladle boiling broth over, top shallots + 1 tbsp koya, lime and sambal alongside.
"""

def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(RECIPE)

if __name__ == "__main__":
    main()
