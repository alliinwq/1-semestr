import random

from config import (
    INGREDIENTS_POOL,
    POTIONS_POOL,
    RECIPE,
    WIN_GOLD,
    MAX_DAYS,
    DAILY_INGREDIENTS,
    INGREDIENT_SLOTS,
    POTION_SLOTS,
    INGREDIENT_STACK,
    POTION_STACK
)

from inventory import add_item, remove_item, count_slots


day = 1
gold = 0

ingredients = {}
potions = {}


def start_day():
    global day

    try:
        print(f"\n========== DAY {day} ==========")

        ingredient_list = list(INGREDIENTS_POOL.keys())

        for i in range(DAILY_INGREDIENTS):
            ingredient = random.choice(ingredient_list)

            result = add_item(
                ingredients,
                ingredient,
                1,
                INGREDIENT_SLOTS,
                INGREDIENT_STACK
            )

            if result:
                print(f"Received: {ingredient}")
            else:
                print(f"Lost: {ingredient}")

    except (ValueError, IndexError, KeyError) as error:
        print(f"Day error: {error}")

    else:
        print("You received your daily ingredients.")

    finally:
        print("Day preparation finished.")


def show_recipes():
    try:
        print("\n========== RECIPES ==========")

        for name, items in RECIPE.items():
            print(f"{name}: {items[0]} + {items[1]}")

    except (KeyError, IndexError) as error:
        print(f"Recipe error: {error}")

    finally:
        print("Recipe list finished.")


def craft_potion(number):
    try:
        if number < 1 or number > 50:
            raise ValueError("Potion number must be from 1 to 50.")

        potion_name = f"Potion_{number}"
        recipe = RECIPE[potion_name]

        for ingredient in recipe:
            if ingredients.get(ingredient, 0) < 1:
                raise ValueError(f"Not enough {ingredient}.")

        result = add_item(
            potions,
            potion_name,
            1,
            POTION_SLOTS,
            POTION_STACK
        )

        if not result:
            raise IndexError("Potion inventory is full!")

        for ingredient in recipe:
            remove_item(ingredients, ingredient, 1)

    except (ValueError, KeyError, IndexError) as error:
        print(f"Crafting error: {error}")

    else:
        print(f"Successfully crafted {potion_name}!")

    finally:
        print("Crafting finished.")


def sell_potions():
    global gold

    try:
        print("\n========== EVENING SALE ==========")

        if not potions:
            print("There are no potions to sell.")
        else:
            total = 0

            for name, quantity in list(potions.items()):
                price = POTIONS_POOL[name]
                total_price = price * quantity

                total += total_price

                print(
                    f"Sold {name} x{quantity} "
                    f"for {total_price} gold."
                )

            gold += total
            potions.clear()

            print(f"Earned today: {total} gold.")
            print(f"Total gold: {gold}.")

    except (ValueError, KeyError) as error:
        print(f"Sale error: {error}")

    else:
        print("Sale completed.")

    finally:
        print("Evening sale finished.")


def show_status():
    print("\n========== PLAYER STATUS ==========")
    print(f"Day: {day}/{MAX_DAYS}")
    print(f"Gold: {gold}/{WIN_GOLD}")
    print(
        f"Ingredients slots: "
        f"{count_slots(ingredients, INGREDIENT_STACK)}"
        f"/{INGREDIENT_SLOTS}"
    )
    print(
        f"Potion slots: "
        f"{count_slots(potions, POTION_STACK)}"
        f"/{POTION_SLOTS}"
    )


def check_game():
    if gold >= WIN_GOLD:
        return "WIN"

    if day > MAX_DAYS:
        return "LOSE"

    return "PLAY"


def end_day():
    global day

    try:
        sell_potions()

        if gold < WIN_GOLD:
            day += 1

            if day <= MAX_DAYS:
                start_day()

    except (ValueError, KeyError, IndexError) as error:
        print(f"End day error: {error}")

    finally:
        print("Day ended.")
