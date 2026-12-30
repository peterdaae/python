"""Factorial and exponentiation."""


def factorial(n: int) -> int:
    if n < 0:
        raise ValueError("Factorial is not defined for negative numbers")
    result = 1
    for i in range(2, n + 1):
        result *= i
    return result


def power(base: int, exponent: int) -> int | float:
    return base**exponent


def main() -> None:
    print(f"5! = {factorial(5)}")
    try:
        base = int(input("Base (integer): "))
        exponent = int(input("Exponent (integer): "))
    except ValueError:
        print("Please enter whole numbers")
        return
    print(f"{base} to the power of {exponent} is {power(base, exponent)}")


if __name__ == "__main__":
    main()
