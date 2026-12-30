"""Read integers from a file and write a report with count, min, max and mean."""

import logging
import statistics
from pathlib import Path

BASE_DIR = Path(__file__).parent
NUMBERS_FILE = BASE_DIR / "data" / "numbers.txt"
REPORT_FILE = BASE_DIR / "output" / "report.txt"

logger = logging.getLogger(__name__)


def read_numbers(path: Path) -> list[int]:
    numbers = []
    for line_number, line in enumerate(path.read_text(encoding="utf-8").splitlines(), start=1):
        value = line.strip()
        if not value:
            continue
        try:
            numbers.append(int(value))
        except ValueError:
            logger.warning("Skipping line %d: %r is not an integer", line_number, value)
    return numbers


def build_report(numbers: list[int]) -> str:
    return (
        f"count : {len(numbers)}\n"
        f"min   : {min(numbers)}\n"
        f"max   : {max(numbers)}\n"
        f"mean  : {statistics.mean(numbers):.2f}\n"
    )


def main() -> None:
    logging.basicConfig(level=logging.INFO)
    try:
        numbers = read_numbers(NUMBERS_FILE)
    except FileNotFoundError:
        logger.error("File not found: %s", NUMBERS_FILE)
        return
    if not numbers:
        logger.error("No numbers found in %s", NUMBERS_FILE)
        return

    report = build_report(numbers)
    REPORT_FILE.parent.mkdir(exist_ok=True)
    REPORT_FILE.write_text(report, encoding="utf-8")
    print(report, end="")


if __name__ == "__main__":
    main()
