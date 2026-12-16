#!/usr/bin/env python3

from alchemy.grimoire.dark_validator import validate_dark_ingredients


def dark_spell_record(spell_name: str, ingredients: str) -> str:
    """Record a dark spell after validating its ingredients."""
    status = validate_dark_ingredients(ingredients)
    return f"{spell_name} ({status})"
