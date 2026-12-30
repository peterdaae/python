"""Check whether a number is prime."""

import math


def is_prime(n: int) -> bool:
    if n < 2:
        return False
    if n % 2 == 0:
        return n == 2
    # A composite number always has a factor no larger than its square root.
    return all(n % divisor for divisor in range(3, math.isqrt(n) + 1, 2))


def main() -> None:
    try:
        n = int(input("Enter a number: "))
    except ValueError:
        print("Please enter a whole number")
        return
    print(f"{n} is {'prime' if is_prime(n) else 'not prime'}")


if __name__ == "__main__":
    main()
