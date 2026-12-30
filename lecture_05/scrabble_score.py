"""Calculate the Scrabble score of a word."""

LETTER_SCORES = {
    **dict.fromkeys("AEILNORSTU", 1),
    **dict.fromkeys("DG", 2),
    **dict.fromkeys("BCMP", 3),
    **dict.fromkeys("FHVWY", 4),
    "K": 5,
    **dict.fromkeys("JX", 8),
    **dict.fromkeys("QZ", 10),
}


def scrabble_score(word: str) -> int:
    return sum(LETTER_SCORES.get(ch, 0) for ch in word.upper())


def main() -> None:
    word = input("Word: ")
    print(f"Score: {scrabble_score(word)}")


if __name__ == "__main__":
    main()
