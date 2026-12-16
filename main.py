import os

ENTRY = """1. Ladle half the broth, about 6 cups, into a jar and freeze it for rice or another soup; nothing is wasted.
2. Boil a kettle. Add 6 cups hot water, 2 potatoes diced small, 1 cup frozen peas or rinsed canned beans, and 1 crushed garlic clove.
3. Simmer 12 minutes until potatoes are tender. Taste; if still harsh, swap 1 cup broth for 1 cup hot water.
4. Stir in 1 tablespoon lemon juice or 2 teaspoons vinegar, 1 tablespoon olive oil, black pepper, and herbs. Rest 2 minutes; serve with plain bread.
Why: dilution halves the salt, unsalted vegetables restore body, and acid and fat soften the remaining saltiness.
"""


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
