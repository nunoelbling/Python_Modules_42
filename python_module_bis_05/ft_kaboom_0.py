#!/usr/bin/env python3

from alchemy.grimoire import dark_spell_record, light_spell_record


def main() -> None:
    """Demonstrate clean imports without circular dependency issues."""
    print("=== Kaboom 0: Clean grimoire imports ===")
    print(light_spell_record("Solar Flare", "sunlight and air"))
    print(dark_spell_record("Abyssal Veil", "shadow and void"))
    print(dark_spell_record("Weak Hex", "dust"))


if __name__ == "__main__":
    main()
