"""Read integers until 0 is entered, then print them in reverse order."""


def read_integers(stop: int = 0) -> list[int]:
    values = []
    while True:
        try:
            value = int(input(f"Enter an integer ({stop} to stop): "))
        except ValueError:
            print("Please enter a whole number")
            continue
        if value == stop:
            return values
        values.append(value)


def main() -> None:
    for value in reversed(read_integers()):
        print(value)


if __name__ == "__main__":
    main()
