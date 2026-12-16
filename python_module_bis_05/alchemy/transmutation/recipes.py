#!/usr/bin/env python3

from alchemy.elements import create_air


def lead_to_gold_recipe() -> str:
    """Transmute lead into gold using air as catalyst."""
    air = create_air()
    return f"Lead transmuted into gold using {air.lower()}"


def stone_to_silver_recipe() -> str:
    """Transmute stone into silver."""
    return "Stone transmuted into silver through distillation"
