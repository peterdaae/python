"""Print every perfect square smaller than a given number."""


def squares_below(limit: int) -> list[int]:
    squares = []
    i = 0
    while i * i < limit:
        squares.append(i * i)
        i += 1
    return squares


def main() -> None:
    try:
        limit = int(input("Enter a number: "))
    except ValueError:
        print("Please enter a whole number")
        return
    print(*squares_below(limit))


if __name__ == "__main__":
    main()
