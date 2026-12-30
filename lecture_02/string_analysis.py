"""Analyse a string: digits, uppercase letters and vowel positions."""

VOWELS = set("aeiouAEIOU")


def count_digits(text: str) -> int:
    return sum(ch.isdigit() for ch in text)


def count_uppercase(text: str) -> int:
    return sum(ch.isupper() for ch in text)


def vowel_positions(text: str) -> list[tuple[int, str]]:
    return [(index, ch) for index, ch in enumerate(text) if ch in VOWELS]


def main() -> None:
    text = input("Write something: ")
    print(f"Digits: {count_digits(text)}")
    print(f"Uppercase letters: {count_uppercase(text)}")
    for index, vowel in vowel_positions(text):
        print(f"Vowel at index {index}: {vowel}")
    if len(text) > 1:
        print(f"Character at index 1: {text[1]}")


if __name__ == "__main__":
    main()
