"""Check whether a word or sentence is a palindrome."""


def is_palindrome(text: str) -> bool:
    """Compare letters and digits only, ignoring case, spaces and punctuation."""
    cleaned = [ch.lower() for ch in text if ch.isalnum()]
    return cleaned == cleaned[::-1]


def main() -> None:
    for word in ("level", "tacocat", "python", "Was it a car or a cat I saw?"):
        result = "Palindrome" if is_palindrome(word) else "Not a palindrome"
        print(f"{word}: {result}")


if __name__ == "__main__":
    main()
