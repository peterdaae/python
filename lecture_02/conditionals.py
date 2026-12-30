"""Conditional expressions and structural pattern matching (match/case)."""

UNLUCKY_FLOOR = 13


def actual_floor(floor: int) -> int:
    """Return the labelled floor in a building that skips floor 13."""
    return floor - 1 if floor > UNLUCKY_FLOOR else floor


def describe_status(status: int) -> str:
    match status:
        case 200:
            return "OK"
        case 400 | 404:
            return "Client error"
        case 500:
            return "Server error"
        case _:
            return "Unknown status"


def main() -> None:
    print(f"Floor 20 is actually floor {actual_floor(20)}")
    for status in (200, 404, 500, 302):
        print(f"{status}: {describe_status(status)}")


if __name__ == "__main__":
    main()
