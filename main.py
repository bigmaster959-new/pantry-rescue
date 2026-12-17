import os

ENTRY = """Midnight Soy-Butter Egg Rice (serves 1, 10 minutes)
Ingredients: 180 g cooked rice (leftover or microwave pouch), 2 eggs, 10 g butter, 15 ml soy sauce, 5 ml sesame oil, 1 tsp sugar, 1 garlic clove minced (or 1/2 tsp powder), black pepper, chilli flakes.
Method:
1. Melt butter in a non-stick pan on medium; fry garlic 30 seconds until fragrant.
2. Add rice, press flat, leave 2 minutes so the bottom crisps. Stir, press again, 1 minute more.
3. Push rice aside. Crack in both eggs, scramble softly 60-90 seconds, fold through while still glossy.
4. Pour soy sauce and sugar around the hot pan edge, not over the rice; toss 30 seconds so it sizzles and coats every grain.
5. Off heat add sesame oil, pepper and chilli. Taste before salting; soy usually did it.
Pro tip: cold day-old rice crisps, fresh rice steams; spread fresh rice on a plate 5 minutes first.
No eggs? Use 80 g drained tuna. No butter? Any oil, plus a pinch more sugar.
"""


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
