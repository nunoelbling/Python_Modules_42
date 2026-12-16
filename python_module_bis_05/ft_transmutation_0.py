#!/usr/bin/env python3

from alchemy.transmutation import lead_to_gold_recipe


def main() -> None:
    """Test importing a function re-exported by subpackage __init__.py."""
    print("=== Transmutation 0: Subpackage entry point ===")
    print(lead_to_gold_recipe())


if __name__ == "__main__":
    main()
