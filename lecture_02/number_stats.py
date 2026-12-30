"""Read numbers until 'exit' and print average, minimum, maximum and range."""

import statistics


def read_numbers() -> list[float]:
    numbers = []
    while True:
        entry = input("Enter a number (or 'exit'): ").strip()
        if entry.lower() == "exit":
            return numbers
        try:
            numbers.append(float(entry))
        except ValueError:
            print(f"'{entry}' is not a number")


def summarize(numbers: list[float]) -> dict[str, float]:
    return {
        "average": statistics.mean(numbers),
        "minimum": min(numbers),
        "maximum": max(numbers),
        "range": max(numbers) - min(numbers),
    }


def main() -> None:
    numbers = read_numbers()
    if not numbers:
        print("No numbers entered")
        return
    for name, value in summarize(numbers).items():
        print(f"{name.capitalize()}: {value:g}")


if __name__ == "__main__":
    main()
