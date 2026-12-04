import game_logic

from config import (
    WIN_GOLD,
    MAX_DAYS,
    INGREDIENT_SLOTS,
    POTION_SLOTS,
    INGREDIENT_STACK,
    POTION_STACK
)

from inventory import show_inventory

from game_logic import (
    ingredients,
    potions,
    start_day,
    show_recipes,
    craft_potion,
    show_status,
    check_game,
    end_day
)


def show_all_inventory():
    print("\n========== INVENTORY ==========")

    print("\n--- Ingredients ---")
    show_inventory(
        ingredients,
        INGREDIENT_SLOTS,
        INGREDIENT_STACK
    )

    print("\n--- Potions ---")
    show_inventory(
        potions,
        POTION_SLOTS,
        POTION_STACK
    )


def main():
    print("================================")
    print("         RPG ALCHEMIST")
    print("================================")
    print(f"Your goal: earn {WIN_GOLD} gold.")
    print(f"You have {MAX_DAYS} days to save your laboratory.")

    try:
        start_day()

        while True:
            status = check_game()

            if status == "WIN":
                print("\n================================")
                print("VICTORY!")
                print("You saved your laboratory!")
                print(f"Your gold: {game_logic.gold}")
                print("================================")
                break

            elif status == "LOSE":
                print("\n================================")
                print("DEFEAT!")
                print("You lost your laboratory!")
                print(f"Your gold: {game_logic.gold}/{WIN_GOLD}")
                print("================================")
                break

            show_status()

            print("\n========== MENU ==========")
            print("1. Show inventory")
            print("2. Show recipes")
            print("3. Craft potion")
            print("4. Sell potions and end day")
            print("5. Exit game")

            try:
                choice = input("\nChoose action: ").strip()

                if choice == "1":
                    show_all_inventory()

                elif choice == "2":
                    show_recipes()

                elif choice == "3":
                    number = input(
                        "Enter potion number (1-50): "
                    ).strip()

                    if not number.isdigit():
                        raise ValueError("Enter a valid number.")

                    craft_potion(int(number))

                elif choice == "4":
                    end_day()

                elif choice == "5":
                    print("You left the game.")
                    break

                else:
                    raise ValueError("Invalid menu choice.")

            except (ValueError, KeyError, IndexError) as error:
                print(f"Input error: {error}")

            else:
                print("\nAction completed.")

            finally:
                print("\n----------------------------")

    except (ValueError, KeyError, IndexError) as error:
        print(f"Game error: {error}")

    finally:
        print("\nThank you for playing RPG Alchemist!")


if __name__ == "__main__":
    main()
