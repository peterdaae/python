"""Print a multiplication table."""


def multiplication_table(size: int) -> list[list[int]]:
    return [[row * col for col in range(1, size + 1)] for row in range(1, size + 1)]


def main() -> None:
    for row in multiplication_table(5):
        print("".join(f"{value:4}" for value in row))


if __name__ == "__main__":
    main()
