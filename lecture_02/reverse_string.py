"""Print each character of a string, then the string reversed."""


def reverse(text: str) -> str:
    return text[::-1]


def main() -> None:
    text = input("Enter something: ")
    for ch in text:
        print(ch)
    print(reverse(text))


if __name__ == "__main__":
    main()
