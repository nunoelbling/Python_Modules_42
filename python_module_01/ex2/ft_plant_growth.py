#!/usr/bin/env python3
class Plant:
    def __init__(self, name: str, height: float, age: int) -> None:
        self.name = name
        self.height = height
        self._age = age

    def show(self) -> None:
        print(f"{self.name}: {self.height}cm, {self._age} days old")

    def grow(self, amount: float) -> None:
        self.height += amount

    def age(self, days: int = 1) -> None:
        self._age += days


if __name__ == "__main__":
    print("=== Garden Plant Growth ===")

    rose = Plant("Rose", 25.0, 30)
    rose.show()
    initial_height = rose.height

    for day in range(1, 8):
        print(f"=== Day {day} ===")
        rose.grow(0.8)
        rose.age(1)
        print(f"{rose.name}: {round(rose.height, 1)}cm, {rose._age} days old")
    total_growth = rose.height - initial_height
    print(f"Growth this week: {round(total_growth, 1)}cm")
