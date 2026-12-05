#!/usr/bin/env python3
class GardenError(Exception):
    """Base exception for garden-related errors."""

    def __init__(
        self, message: str = "Unknown garden error"
    ) -> None:
        super().__init__(message)


class PlantError(GardenError):
    """Exception raised for plant-specific problems."""

    def __init__(
        self, message: str = "Unknown plant error"
    ) -> None:
        super().__init__(message)


class WaterError(GardenError):
    """Exception raised for watering-related problems."""

    def __init__(
        self, message: str = "Unknown water error"
    ) -> None:
        super().__init__(message)


def check_plant_health(is_wilting: bool) -> None:
    """Raises PlantError if the plant is wilting."""
    if is_wilting:
        raise PlantError("The tomato plant is wilting!")


def check_water_tank(water_liters: int) -> None:
    """Raises WaterError if there is not enough water."""
    if water_liters < 10:
        raise WaterError("Not enough water in the tank!")


def test_custom_errors() -> None:
    """Demonstrates custom exceptions and inheritance catching."""
    print("Custom Garden Errors Demo ===")

    print("\nTesting PlantError...")
    try:
        check_plant_health(True)
    except PlantError as e:
        print(f"Caught PlantError: {e}")

    print("\nTesting WaterError...")
    try:
        check_water_tank(5)
    except WaterError as e:
        print(f"Caught WaterError: {e}")

    print("\nTesting catching all garden errors...")
    try:
        check_plant_health(True)
    except GardenError as e:
        print(f"Caught GardenError: {e}")

    try:
        check_water_tank(5)
    except GardenError as e:
        print(f"Caught GardenError: {e}")

    print("\nAll custom error types work correctly!")


if __name__ == "__main__":
    test_custom_errors()
