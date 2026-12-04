def count_slots(inventory, max_stack):
    slots = 0

    for quantity in inventory.values():
        slots += (quantity + max_stack - 1) // max_stack

    return slots


def add_item(inventory, name, count, max_slots, max_stack):
    try:
        if count <= 0:
            raise ValueError("Count must be positive.")

        current = inventory.get(name, 0)

        used_slots = count_slots(inventory, max_stack)
        free_slots = max_slots - used_slots

        free_existing = 0

        if current > 0:
            free_existing = max_stack - current % max_stack

            if free_existing == max_stack:
                free_existing = 0

        available = free_existing + free_slots * max_stack

        if count > available:
            raise IndexError("Inventory is full!")

        inventory[name] = current + count

    except (ValueError, IndexError) as error:
        print(f"Inventory error: {error}")
        return False

    else:
        return True

    finally:
        print("Inventory operation finished.")


def remove_item(inventory, name, count):
    try:
        if count <= 0:
            raise ValueError("Count must be positive.")

        if name not in inventory:
            raise KeyError("Item not found.")

        if inventory[name] < count:
            raise ValueError("Not enough items.")

        inventory[name] -= count

        if inventory[name] == 0:
            del inventory[name]

    except (ValueError, KeyError) as error:
        print(f"Removal error: {error}")
        return False

    else:
        return True

    finally:
        print("Removal operation finished.")


def show_inventory(inventory, max_slots, max_stack):
    print(f"Used slots: {count_slots(inventory, max_stack)}/{max_slots}")

    if not inventory:
        print("Inventory is empty.")
    else:
        items = map(
            lambda item: f"{item[0]}: {item[1]}",
            inventory.items()
        )

        for item in items:
            print(item)
