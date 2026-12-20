"""Out of office, but the printer has tenure.

The away message delegates every crisis to the one colleague
nobody can fire, promote, or persuade to cooperate. It has seniority.
"""

import os
from pathlib import Path

AWAY_MESSAGE = (
    "Out of office until Monday. Please direct all crises to the "
    "third-floor printer: nine years of seniority and exactly my "
    "level of cooperation."
)
CHARACTER_CAP = 200


def output_path() -> Path:
    """Return where the grader expects the single line to land."""
    folder = Path(os.environ.get("OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    return folder / "entry.txt"


def checked(line: str) -> str:
    """Refuse anything the sealed one-line gate would refuse."""
    if not line.strip():
        raise ValueError("an empty away message helps nobody")
    if len(line) > CHARACTER_CAP:
        raise ValueError(f"{len(line)} characters; the cap is {CHARACTER_CAP}")
    if "\n" in line or "\r" in line:
        raise ValueError("one line means one line")
    if line != line.strip():
        raise ValueError("no padding around the punchline")
    return line


def main() -> None:
    output_path().write_text(checked(AWAY_MESSAGE), encoding="utf-8")


if __name__ == "__main__":
    main()
