"""Common list operations. Every function returns a new list and leaves the input unchanged."""


def swap_first_last(values: list[int]) -> list[int]:
    if len(values) < 2:
        return values.copy()
    return [values[-1], *values[1:-1], values[0]]


def rotate_right(values: list[int]) -> list[int]:
    return values[-1:] + values[:-1]


def zero_even(values: list[int]) -> list[int]:
    return [0 if value % 2 == 0 else value for value in values]


def remove_middle(values: list[int]) -> list[int]:
    middle = len(values) // 2
    return values[:middle] + values[middle + 1:]


def main() -> None:
    values = [1, 2, 3, 4, 5]
    print(f"Original:         {values}")
    print(f"Swap first/last:  {swap_first_last(values)}")
    print(f"Rotate right:     {rotate_right(values)}")
    print(f"Even set to zero: {zero_even(values)}")
    print(f"Middle removed:   {remove_middle(values)}")


if __name__ == "__main__":
    main()
