"""Unit conversions and basic geometry: weight, age, circles and spheres."""

import math
from datetime import date

KG_TO_POUNDS = 2.20462


def kg_to_pounds(kilograms: float) -> float:
    return kilograms * KG_TO_POUNDS


def age_from_birth_year(birth_year: int, current_year: int | None = None) -> int:
    current_year = current_year or date.today().year
    return current_year - birth_year


def circle_area(radius: float) -> float:
    return math.pi * radius**2


def circle_circumference(radius: float) -> float:
    return 2 * math.pi * radius


def sphere_volume(radius: float) -> float:
    return 4 / 3 * math.pi * radius**3


def sphere_surface_area(radius: float) -> float:
    return 4 * math.pi * radius**2


def main() -> None:
    try:
        weight = float(input("Weight in kg: "))
        birth_year = int(input("Year of birth: "))
        radius = float(input("Radius: "))
    except ValueError:
        print("Invalid input, please enter numbers only")
        return

    print(f"Weight in pounds: {kg_to_pounds(weight):.2f}")
    print(f"Age: {age_from_birth_year(birth_year)}")
    print(f"Circle area: {circle_area(radius):.2f}, circumference: {circle_circumference(radius):.2f}")
    print(f"Sphere volume: {sphere_volume(radius):.2f}, surface area: {sphere_surface_area(radius):.2f}")


if __name__ == "__main__":
    main()
