#!/usr/bin/env python3


def validate_light_ingredients(ingredients: str) -> str:
    """Validate ingredients for light magic."""
    cleaned = ingredients.strip()
    if not cleaned:
        return f"{ingredients} - INVALID"
    return f"{cleaned} - VALID"
