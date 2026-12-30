"""Merge two lists without duplicates (keeping order) and split the result in half."""


def merge_unique(first: list[int], second: list[int]) -> list[int]:
    return list(dict.fromkeys(first + second))


def split_in_half(values: list[int]) -> tuple[list[int], list[int]]:
    middle = len(values) // 2
    return values[:middle], values[middle:]


def main() -> None:
    merged = merge_unique([1, 2, 3, 4], [3, 4, 5, 6])
    first_half, second_half = split_in_half(merged)
    print(first_half)
    print(second_half)


if __name__ == "__main__":
    main()
