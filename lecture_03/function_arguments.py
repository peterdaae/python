"""Function arguments: defaults, *args, **kwargs and functions as arguments."""

from collections.abc import Callable


def greet(name: str, greeting: str = "Hello") -> str:
    return f"{greeting}, {name}"


def total(*numbers: float) -> float:
    return sum(numbers)


def print_user_info(**info: object) -> None:
    for key, value in info.items():
        print(f"{key}: {value}")


def apply(operation: Callable[[float, float], float], x: float, y: float) -> float:
    return operation(x, y)


def main() -> None:
    print(greet("Peter"))
    print(greet("Peter", greeting="Hi"))
    print(total(1, 2, 3, 4))
    print_user_info(name="Peter", city="Bergen")
    print(apply(lambda a, b: a * b, 6, 7))


if __name__ == "__main__":
    main()
