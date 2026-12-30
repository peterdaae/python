"""Simulate rolling two dice and show how often each total appears."""

import random
from collections import Counter


def roll_two_dice() -> int:
    return random.randint(1, 6) + random.randint(1, 6)


def simulate(rolls: int) -> Counter[int]:
    return Counter(roll_two_dice() for _ in range(rolls))


def main() -> None:
    rolls = 1000
    counts = simulate(rolls)
    for total in range(2, 13):
        print(f"Total: {total:<3} {counts[total] / rolls:6.2%}")


if __name__ == "__main__":
    main()
