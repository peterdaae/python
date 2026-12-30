"""List basics: indexing, negative indices and iteration."""


def main() -> None:
    numbers = [24, 35, 11, 65, 9, 93, 45]

    print(f"Last element: {numbers[-1]}")

    for index, value in enumerate(numbers):
        print(index, value)

    numbers.insert(1, 36)
    print(f"After inserting 36 at index 1: {numbers}")


if __name__ == "__main__":
    main()
