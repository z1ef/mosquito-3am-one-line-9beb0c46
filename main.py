"""One line from the mosquito that found you at 3 a.m."""

from pathlib import Path

LINE = (
    "3:07 a.m., hiding in your left slipper: "
    "bit your ankle bone—room service, extra itchy."
)


def main() -> None:
    Path("/output/entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
