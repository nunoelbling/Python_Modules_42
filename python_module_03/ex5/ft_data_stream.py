#!/usr/bin/env python3

import random
from typing import Generator

PLAYERS: list[str] = ["alice", "bob", "charlie", "dylan"]
ACTIONS: list[str] = [
    "run",
    "eat",
    "sleep",
    "grab",
    "move",
    "climb",
    "swim",
    "release",
    "use",
]


def gen_event() -> Generator[tuple[str, str], None, None]:
    """Endless generator yielding random (player, action) tuples."""
    while True:
        player = random.choice(PLAYERS)
        action = random.choice(ACTIONS)
        yield (player, action)


def consume_event(
    events: list[tuple[str, str]],
) -> Generator[tuple[str, str], None, None]:
    """Randomly pops and yields events from a list until empty."""
    while events:
        idx = random.randrange(len(events))
        event = events.pop(idx)
        yield event


def main() -> None:
    """Demonstrates streaming events and consuming a list via generator."""
    print("Game Data Stream Processor")

    stream = gen_event()
    for i in range(1000):
        player, action = next(stream)
        print(f"Event {i}: Player {player} did action {action}")

    sample_events: list[tuple[str, str]] = [next(stream) for _ in range(10)]
    print(f"Built list of 10 events: {sample_events}")

    for event in consume_event(sample_events):
        print(f"Got event from list: {event}")
        print(f"Remains in list: {sample_events}")


if __name__ == "__main__":
    main()
