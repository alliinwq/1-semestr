import random


INGREDIENTS_POOL = {}

for i in range(1, 205):
    name = f"Ingredient_{i}"
    INGREDIENTS_POOL[name] = random.randint(5, 20)


POTIONS_POOL = {}

for i in range(1, 51):
    name = f"Potion_{i}"
    POTIONS_POOL[name] = random.randint(40, 150)


RECIPE = {}

ingredients_list = list(INGREDIENTS_POOL.keys())

for i in range(1, 51):
    ingredient_1 = ingredients_list[(i * 3) % len(ingredients_list)]
    ingredient_2 = ingredients_list[(i * 7) % len(ingredients_list)]

    if ingredient_1 == ingredient_2:
        ingredient_2 = ingredients_list[(i * 7 + 1) % len(ingredients_list)]

    RECIPE[f"Potion_{i}"] = [ingredient_1, ingredient_2]


WIN_GOLD = 1000
MAX_DAYS = 10
DAILY_INGREDIENTS = 5

INGREDIENT_SLOTS = 25
POTION_SLOTS = 10

INGREDIENT_STACK = 25
POTION_STACK = 10
