#!/usr/bin/env python3


def validate_dark_ingredients(ingredients: str) -> str:
    """Validate ingredients for dark magic."""
    cleaned = ingredients.strip().lower()
    if "shadow" in cleaned or "void" in cleaned:
        return f"{ingredients} - VALID"
    return f"{ingredients} - INVALID"
