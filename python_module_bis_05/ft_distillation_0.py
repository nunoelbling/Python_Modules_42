#!/usr/bin/env python3

from alchemy.transmutation import recipes


def main() -> None:
    """Test importing a submodule from a subpackage."""
    print("=== Distillation 0: Submodule access ===")
    print(recipes.lead_to_gold_recipe())
    print(recipes.stone_to_silver_recipe())


if __name__ == "__main__":
    main()
