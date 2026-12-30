"""Calculate fuel cost per 100 miles and the driving range of a full tank."""


def cost_per_100_miles(miles_per_gallon: float, price_per_gallon: float) -> float:
    if miles_per_gallon <= 0:
        raise ValueError("Fuel efficiency must be greater than zero")
    return 100 / miles_per_gallon * price_per_gallon


def driving_range(gallons: float, miles_per_gallon: float) -> float:
    return gallons * miles_per_gallon


def main() -> None:
    try:
        gallons = float(input("Gallons in the tank: "))
        mpg = float(input("Miles per gallon: "))
        price = float(input("Price per gallon: "))
        cost = cost_per_100_miles(mpg, price)
    except ValueError as error:
        print(f"Invalid input: {error}")
        return

    print(f"Cost per 100 miles: {cost:.2f}")
    print(f"Driving range: {driving_range(gallons, mpg):.1f} miles")


if __name__ == "__main__":
    main()
