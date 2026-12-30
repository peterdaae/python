"""Minimum, maximum and mean of a list."""

import statistics


def describe(values: list[float]) -> tuple[float, float, float]:
    return min(values), max(values), statistics.mean(values)


def main() -> None:
    values = [12, 24, 36, 11, 64, 94, 23, 75, 26]
    smallest, largest, mean = describe(values)
    print(f"Min: {smallest}, max: {largest}, mean: {mean:.2f}")


if __name__ == "__main__":
    main()
