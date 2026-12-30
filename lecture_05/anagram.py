"""Check whether two words are anagrams of each other."""

from collections import Counter


def is_anagram(first: str, second: str) -> bool:
    def normalize(word: str) -> Counter[str]:
        return Counter(ch.lower() for ch in word if not ch.isspace())

    return normalize(first) == normalize(second)


def main() -> None:
    first = input("First word: ")
    second = input("Second word: ")
    print("ANAGRAM" if is_anagram(first, second) else "NOT ANAGRAM")


if __name__ == "__main__":
    main()
