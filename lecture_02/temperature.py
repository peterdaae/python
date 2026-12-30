"""Convert temperatures between Celsius and Fahrenheit."""


def celsius_to_fahrenheit(celsius: float) -> float:
    return celsius * 9 / 5 + 32


def fahrenheit_to_celsius(fahrenheit: float) -> float:
    return (fahrenheit - 32) * 5 / 9


def main() -> None:
    for celsius in range(-10, 41, 10):
        print(f"{celsius:>4} °C = {celsius_to_fahrenheit(celsius):6.1f} °F")


if __name__ == "__main__":
    main()
