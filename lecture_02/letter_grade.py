"""Convert numeric scores (0-100) to letter grades until the user quits."""

GRADE_THRESHOLDS = ((90, "A"), (80, "B"), (70, "C"), (60, "D"), (0, "F"))


def letter_grade(score: int) -> str:
    if not 0 <= score <= 100:
        raise ValueError("Score must be between 0 and 100")
    for threshold, grade in GRADE_THRESHOLDS:
        if score >= threshold:
            return grade
    raise AssertionError("unreachable")


def main() -> None:
    while True:
        entry = input("Enter a score 0-100 (or 'q' to quit): ").strip()
        if entry.lower() == "q":
            break
        try:
            score = int(entry)
            print(f"{score} -> {letter_grade(score)}")
        except ValueError:
            print("Please enter a whole number between 0 and 100")


if __name__ == "__main__":
    main()
