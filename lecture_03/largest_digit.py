"""Find the largest digit in a number."""


def largest_digit(number: int) -> int:
    return max(int(digit) for digit in str(abs(number)))


def main() -> None:
    number = 3901827
    print(f"Largest digit in {number}: {largest_digit(number)}")


if __name__ == "__main__":
    main()
