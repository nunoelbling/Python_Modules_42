#!/usr/bin/env python3

from alchemy.grimoire.light_validator import validate_light_ingredients


def light_spell_allowed_ingredients() -> list[str]:
    """Return approved ingredients for light spells."""
    return ["earth", "air", "fire", "water"]


def light_spell_record(spell_name: str, ingredients: str) -> str:
    """Record a light spell after validating its ingredients."""
    status = validate_light_ingredients(ingredients)
    return f"{spell_name} ({status})"
