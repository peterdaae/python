"""Swap the first and second half of a list."""


def swap_halves(values: list[int]) -> list[int]:
    middle = len(values) // 2
    return values[middle:] + values[:middle]


def main() -> None:
    print(swap_halves([1, 4, 9, 16, 25, 36]))


if __name__ == "__main__":
    main()
