"""Taste of home, one line, one trick."""

from pathlib import Path

LINE = (
    "Mom's tomato egg stir-fry tastes like home because she fries the "
    "eggs in smoking-hot oil first, then lets the tomatoes collapse "
    "into a sweet, steaming sauce around them."
)


def emit() -> None:
    target = Path("/output/entry.txt")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(LINE + "\n", encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    emit()
