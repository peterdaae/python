"""Count log lines per level in a server log and write a summary file."""

from collections import Counter
from pathlib import Path

BASE_DIR = Path(__file__).parent
LOG_FILE = BASE_DIR / "data" / "server.log"
SUMMARY_FILE = BASE_DIR / "output" / "summary.txt"

LEVELS = ("ERROR", "WARNING", "INFO", "DEBUG")


def summarize_log(lines: list[str]) -> tuple[Counter[str], int]:
    """Return a count per log level and the number of malformed lines.

    A valid line has the form ``<date> <LEVEL> <message>``. Blank lines are skipped.
    """
    counts: Counter[str] = Counter({level: 0 for level in LEVELS})
    bad_lines = 0
    for line in lines:
        parts = line.split(maxsplit=2)
        if not parts:
            continue
        if len(parts) == 3 and parts[1].upper() in LEVELS:
            counts[parts[1].upper()] += 1
        else:
            bad_lines += 1
    return counts, bad_lines


def main() -> None:
    lines = LOG_FILE.read_text(encoding="utf-8").splitlines()
    counts, bad_lines = summarize_log(lines)

    report = "".join(f"{level}: {counts[level]}\n" for level in LEVELS)
    report += f"Malformed lines: {bad_lines}\n"

    SUMMARY_FILE.parent.mkdir(exist_ok=True)
    SUMMARY_FILE.write_text(report, encoding="utf-8")
    print(report, end="")


if __name__ == "__main__":
    main()
