#!/usr/bin/env python3

from alchemy import invisibility_potion, strength_potion
from alchemy.elements import create_air, create_earth


def main() -> None:
    """Test package initialization and submodule imports."""
    print("=== Alembic 1: Package & sub-module ===")
    print(create_earth())
    print(create_air())
    print(strength_potion())
    print(invisibility_potion())


if __name__ == "__main__":
    main()
