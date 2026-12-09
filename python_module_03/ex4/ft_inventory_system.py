#!/usr/bin/env python3

import sys


def parse_inventory(raw_args: list[str]) -> dict[str, int]:
    """Parses '<item>:<qty>' arguments into an inventory dictionary."""
    inventory: dict[str, int] = {}
    for entry in raw_args:
        if ":" not in entry:
            print(f"Error invalid parameter '{entry}'")
            continue

        item_name, raw_qty = entry.split(":", 1)
        item_name = item_name.strip()
        raw_qty = raw_qty.strip()

        if not item_name or not raw_qty:
            print(f"Error invalid parameter '{entry}'")
            continue

        if item_name in inventory:
            print(f"Redundant item '{item_name}' discarding")
            continue

        try:
            qty = int(raw_qty)
        except ValueError as err:
            print(f"Quantity error for '{item_name}'")
            print(err)
            continue

        inventory.update({item_name: qty})

    return inventory


def main() -> None:
    """Runs inventory analysis and updates from CLI arguments."""
    print("Inventory System Analysis ===")
    inventory = parse_inventory(sys.argv[1:])

    if not inventory:
        print("Got inventory: {}")
        return

    print(f"Got inventory: {inventory}")
    items = list(inventory.keys())
    print(f"Item list: {items}")

    quantities = list(inventory.values())
    total_qty = sum(quantities)
    print(f"Total quantity of the {len(items)} items: {total_qty}")

    for name, qty in inventory.items():
        pct = round((qty / total_qty) * 100, 1) if total_qty > 0 else 0.0
        print(f"Item {name} represents {pct}%")

    most_item = items[0]
    least_item = items[0]
    for name in items[1:]:
        if inventory[name] > inventory[most_item]:
            most_item = name
        if inventory[name] < inventory[least_item]:
            least_item = name

    print(
        f"Item most abundant: {most_item} "
        f"with quantity {inventory[most_item]}"
    )
    print(
        f"Item least abundant: {least_item} "
        f"with quantity {inventory[least_item]}"
    )

    inventory.update({"magic_item": 1})
    print(f"Updated inventory: {inventory}")


if __name__ == "__main__":
    main()
