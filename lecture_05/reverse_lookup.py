"""Find every key in a dictionary that maps to a given value."""


def reverse_lookup(mapping: dict[str, int], value: int) -> list[str]:
    return [key for key, item in mapping.items() if item == value]


def main() -> None:
    letters = {"a": 1, "b": 2, "c": 1, "d": 3, "e": 1}
    print(reverse_lookup(letters, 1))


if __name__ == "__main__":
    main()
