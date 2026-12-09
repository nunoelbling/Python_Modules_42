#!/usr/bin/env python3

import random


def main() -> None:
    """Demonstrates list and dictionary comprehensions on player data."""
    print("Game Data Alchemist ===")

    initial_players: list[str] = [
        "Alice",
        "bob",
        "Charlie",
        "dylan",
        "Emma",
        "Gregory",
        "john",
        "kevin",
        "Liam",
    ]
    print(f"Initial list of players: {initial_players}")

    all_capitalized: list[str] = [
        name.capitalize() for name in initial_players
    ]
    print(f"New list with all names capitalized: {all_capitalized}")

    only_capitalized: list[str] = [
        name for name in initial_players if name == name.capitalize()
    ]
    print(f"New list of capitalized names only: {only_capitalized}")

    score_dict: dict[str, int] = {
        name: random.randint(50, 950) for name in all_capitalized
    }
    print(f"Score dict: {score_dict}")

    average = round(sum(score_dict.values()) / len(score_dict), 2)
    print(f"Score average is {average}")

    high_scores: dict[str, int] = {
        name: score for name, score in score_dict.items() if score > average
    }
    print(f"High scores: {high_scores}")


if __name__ == "__main__":
    main()
