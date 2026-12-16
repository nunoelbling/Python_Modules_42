#!/usr/bin/env python3

from alchemy.elements import create_air, create_earth
from elements import create_fire, create_water


def strength_potion() -> str:
    """Brew a strength potion using fire and earth."""
    return (
        f"Strength potion brewed with {create_fire().lower()} "
        f"and {create_earth().lower()}"
    )


def invisibility_potion() -> str:
    """Brew an invisibility potion using air and water."""
    return (
        f"Invisibility potion brewed with {create_air().lower()} "
        f"and {create_water().lower()}"
    )
