#!/usr/bin/env python3

import random

ALL_ACHIEVEMENTS: list[str] = [
    "Crafting Genius",
    "World Savior",
    "Master Explorer",
    "Collector Supreme",
    "Untouchable",
    "Boss Slayer",
    "Strategist",
    "Speed Runner",
    "Survivor",
    "Treasure Hunter",
    "First Steps",
    "Sharp Mind",
    "Hidden Path Finder",
]


def gen_player_achievements() -> set[str]:
    """Randomly picks a subset of achievements and returns it as a set."""
    count = random.randint(4, len(ALL_ACHIEVEMENTS) - 2)
    picked = random.sample(ALL_ACHIEVEMENTS, count)
    return set(picked)


def main() -> None:
    """Analyzes player achievement sets using union, intersection, diff."""
    print("Achievement Tracker System")

    players: dict[str, set[str]] = {
        "Alice": gen_player_achievements(),
        "Bob": gen_player_achievements(),
        "Charlie": gen_player_achievements(),
        "Dylan": gen_player_achievements(),
    }

    for name, ach in players.items():
        print(f"Player {name}: {ach}")

    all_sets = list(players.values())
    distinct = set().union(*all_sets)
    common = set.intersection(*all_sets)
    all_achievements = set(ALL_ACHIEVEMENTS)

    print(f"All distinct achievements: {distinct}")
    print(f"Common achievements: {common}")

    for name, ach in players.items():
        others = set().union(
            *(s for p, s in players.items() if p != name)
        )
        unique_to_player = ach.difference(others)
        missing_to_player = all_achievements.difference(ach)
        print(f"Only {name} has: {unique_to_player}")
        print(f"{name} is missing: {missing_to_player}")


if __name__ == "__main__":
    main()
