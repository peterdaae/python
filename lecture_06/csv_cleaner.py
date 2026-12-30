"""Validate a CSV of users, writing valid rows and an error report to separate files."""

import csv
from pathlib import Path

BASE_DIR = Path(__file__).parent
USERS_FILE = BASE_DIR / "data" / "users.csv"
OUTPUT_DIR = BASE_DIR / "output"
CLEAN_FILE = OUTPUT_DIR / "users_clean.csv"
ERROR_FILE = OUTPUT_DIR / "users_errors.txt"

EXPECTED_COLUMNS = 4
MINIMUM_AGE = 18


def validate_row(row: list[str]) -> str | None:
    """Return a description of the first problem in the row, or None if it is valid."""
    if len(row) != EXPECTED_COLUMNS:
        return f"expected {EXPECTED_COLUMNS} columns, got {len(row)}"
    user_id, name, age, email = (field.strip() for field in row)
    if not user_id.isdigit():
        return f'invalid id "{user_id}"'
    if not name:
        return "missing name"
    if not age.isdigit():
        return f'invalid age "{age}"'
    if int(age) < MINIMUM_AGE:
        return f"underage ({age})"
    if "@" not in email:
        return f'invalid email "{email}"'
    return None


def clean_users(source: Path) -> tuple[list[str], list[list[str]], list[str]]:
    """Split the file into its header, the valid rows and error messages."""
    with source.open(newline="", encoding="utf-8") as file:
        reader = csv.reader(file)
        header = next(reader, [])
        valid_rows: list[list[str]] = []
        errors: list[str] = []
        for line_number, row in enumerate(reader, start=2):
            if not row:
                continue
            problem = validate_row(row)
            if problem:
                errors.append(f"Line {line_number}: {problem}")
            else:
                valid_rows.append([field.strip() for field in row])
    return header, valid_rows, errors


def main() -> None:
    try:
        header, valid_rows, errors = clean_users(USERS_FILE)
    except FileNotFoundError:
        print(f"File not found: {USERS_FILE}")
        return

    OUTPUT_DIR.mkdir(exist_ok=True)
    with CLEAN_FILE.open("w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow(header)
        writer.writerows(valid_rows)
    ERROR_FILE.write_text("\n".join(errors) + "\n", encoding="utf-8")

    print("Errors:")
    print("\n".join(errors))
    print("\nValid rows:")
    print(CLEAN_FILE.read_text(encoding="utf-8"), end="")


if __name__ == "__main__":
    main()
