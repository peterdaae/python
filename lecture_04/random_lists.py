"""Exercises on lists of random numbers."""

import random


def random_list(length: int, low: int = 1, high: int = 10) -> list[int]:
    return [random.randint(low, high) for _ in range(length)]


def count_even_odd(values: list[int]) -> tuple[int, int]:
    even = sum(1 for value in values if value % 2 == 0)
    return even, len(values) - even


def remove_odd(values: list[int]) -> list[int]:
    return [value for value in values if value % 2 == 0]


def contain_same_elements(a: list[int], b: list[int]) -> bool:
    return set(a) == set(b)


def sum_without_smallest(values: list[int]) -> int:
    return sum(values) - min(values) if values else 0


def remove_duplicates(items: list) -> list:
    """Remove duplicates while keeping the first occurrence of each item."""
    return list(dict.fromkeys(items))


def main() -> None:
    values = random_list(10)
    print(f"Random list: {values}")
    print(" | ".join(map(str, values)))
    print(f"Sum: {sum(values)}")

    even, odd = count_even_odd(values)
    print(f"Even: {even}, odd: {odd}")
    print(f"Without odd numbers: {remove_odd(values)}")

    extended = sorted(values + random_list(10, 0, 99))
    print(f"Extended and sorted: {extended}")
    print(f"Sum without the smallest: {sum_without_smallest(values)}")

    a = [1, 4, 9, 16, 9, 7, 4, 9, 11]
    b = [11, 11, 7, 9, 16, 4, 1]
    print(f"Same elements: {contain_same_elements(a, b)}")

    pairs = [(1, 2), (5, 7), (1, 2), (4, 3), (1, 2)]
    print(f"Unique tuples: {remove_duplicates(pairs)}")


if __name__ == "__main__":
    main()
