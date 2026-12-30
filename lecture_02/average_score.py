"""Collect scores for a student until -1 is entered, then print the average."""

import statistics

STOP_VALUE = -1


def read_scores() -> list[int]:
    scores = []
    while True:
        try:
            score = int(input(f"Enter score ({STOP_VALUE} to stop): "))
        except ValueError:
            print("Please enter a whole number")
            continue
        if score == STOP_VALUE:
            return scores
        scores.append(score)


def main() -> None:
    first_name = input("First name: ")
    last_name = input("Last name: ")
    scores = read_scores()
    if not scores:
        print("No scores entered")
        return
    print(f"Average for {first_name} {last_name}: {statistics.mean(scores):.2f}")


if __name__ == "__main__":
    main()
