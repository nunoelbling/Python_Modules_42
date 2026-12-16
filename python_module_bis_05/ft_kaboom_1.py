#!/usr/bin/env python3


def main() -> None:
    """Show how circular imports happen and how to resolve them."""
    print("=== Kaboom 1: Circular imports & resolution ===")
    print(
        "Circular import occurs when module A imports B at top-level "
        "while B imports A at top-level before definitions finish."
    )
    print(
        "Fix: decouple shared helpers into a dedicated module "
        "(like light_validator.py) or import inside the function."
    )


if __name__ == "__main__":
    main()
