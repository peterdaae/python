"""A small calculator that maps operator symbols to functions."""

import operator
from collections.abc import Callable

OPERATIONS: dict[str, Callable[[float, float], float]] = {
    "+": operator.add,
    "-": operator.sub,
    "*": operator.mul,
    "/": operator.truediv,
}


def calculate(x: float, symbol: str, y: float) -> float:
    try:
        operation = OPERATIONS[symbol]
    except KeyError:
        raise ValueError(f"Unsupported operator: {symbol}") from None
    if symbol == "/" and y == 0:
        raise ZeroDivisionError("Cannot divide by zero")
    return operation(x, y)


def main() -> None:
    try:
        x = float(input("First number: "))
        symbol = input("Operator (+, -, *, /): ").strip()
        y = float(input("Second number: "))
        print(f"Result: {calculate(x, symbol, y):g}")
    except (ValueError, ZeroDivisionError) as error:
        print(f"Error: {error}")


if __name__ == "__main__":
    main()
