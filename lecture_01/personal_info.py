"""Read personal details and print them back with the user's initials."""


def initials(first_name: str, last_name: str) -> str:
    return f"{first_name[:1]}{last_name[:1]}".upper()


def main() -> None:
    first_name = input("First name: ").strip()
    last_name = input("Last name: ").strip()
    try:
        age = int(input("Age: "))
        weight = float(input("Weight (kg): "))
    except ValueError:
        print("Age must be a whole number and weight a number")
        return

    print(f"Your name is {first_name.upper()} {last_name.upper()}")
    print(f"Your initials are {initials(first_name, last_name)}")
    print(f"Your age is {age}")
    print(f"Your weight is {weight} kg")


if __name__ == "__main__":
    main()
