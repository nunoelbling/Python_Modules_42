#!/usr/bin/env python3
class GardenError(Exception):
    """Base exception for garden-related errors."""

    def __init__(self, message: str = "Unknown garden error") -> None:
        super().__init__(message)


class PlantError(GardenError):
    """Exception raised for plant-specific problems."""

    def __init__(self, message: str = "Unknown plant error") -> None:
        super().__init__(message)


def water_plant(plant_name: str) -> None:
    """Waters a plant if its name is capitalized, else raises PlantError."""
    if not plant_name or plant_name != plant_name.capitalize():
        raise PlantError(f"Invalid plant name to water: '{plant_name}'")
    print(f"Watering {plant_name}: [OK]")


def run_watering_cycle(plants: list[str]) -> None:
    """Runs a watering cycle and ensures cleanup via finally."""
    print("Opening watering system")
    try:
        for plant in plants:
            water_plant(plant)
    except PlantError as e:
        print(f"Caught PlantError: {e}")
        print(".. ending tests and returning to main")
        return
    finally:
        print("Closing watering system")


def test_watering_system() -> None:
    """Tests normal watering and error recovery with cleanup."""
    print("Garden Watering System ===")

    print("\nTesting valid plants...")
    run_watering_cycle(["Tomato", "Lettuce", "Carrots"])

    print("\nTesting invalid plants...")
    run_watering_cycle(["Tomato", "lettuce", "Carrots"])

    print("\nCleanup always happens, even with errors!")


if __name__ == "__main__":
    test_watering_system()
