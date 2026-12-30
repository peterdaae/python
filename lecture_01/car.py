"""A simple Car class demonstrating attributes and methods."""

from dataclasses import dataclass

MODERN_CAR_YEAR = 2000


@dataclass
class Car:
    make: str
    model: str
    year: int
    color: str

    def drive(self) -> None:
        print(f"Driving the {self.make} {self.model}")

    def stop(self) -> None:
        print(f"Stopping the {self.make} {self.model}")

    @property
    def is_modern(self) -> bool:
        return self.year >= MODERN_CAR_YEAR

    def describe_age(self) -> str:
        age_label = "new" if self.is_modern else "old"
        return f"The car is {age_label} (from {self.year})"


def main() -> None:
    car = Car(make="Volvo", model="V70", year=2004, color="silver")
    car.drive()
    print(car.describe_age())
    car.stop()


if __name__ == "__main__":
    main()
