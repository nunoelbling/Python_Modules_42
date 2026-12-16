#!/usr/bin/env python3

import elements


def main() -> None:
    """Test importing a top-level module."""
    print("=== Alembic 0: Top-level module ===")
    print(elements.create_fire())
    print(elements.create_water())


if __name__ == "__main__":
    main()
