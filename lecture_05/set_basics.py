"""Sets: unique values, membership, adding and removing, and set operations."""


def main() -> None:
    # A set stores unique values, so duplicates disappear.
    numbers = [1, 2, 3, 4, 5, 1, 1, 5, 3]
    print(f"Unique numbers: {set(numbers)}")

    fruits = {"banana", "apple", "pineapple"}
    print(f"{len(fruits)} fruits, contains apple: {'apple' in fruits}")

    fruits.add("kiwi")
    fruits.remove("kiwi")  # raises KeyError if the item is missing
    fruits.discard("mango")  # does nothing if the item is missing

    # Sets have no order; sorted() returns a sorted list.
    for fruit in sorted(fruits):
        print(fruit)

    common = {"banana", "apple"}
    exotic = {"banana", "apple", "dragonfruit"}
    northern = {"banana", "kiwi", "mango"}

    print(f"common is a subset of exotic: {common <= exotic}")
    print(f"common is a subset of northern: {common <= northern}")
    print(f"Union: {exotic | northern}")
    print(f"Intersection: {exotic & northern}")
    print(f"Difference: {exotic - northern}")
    print(f"Symmetric difference: {exotic ^ northern}")


if __name__ == "__main__":
    main()
