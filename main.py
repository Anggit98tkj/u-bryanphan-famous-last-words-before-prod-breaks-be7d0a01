"""Write the one line an AI coding agent says right before it breaks production."""

from pathlib import Path

LINE = "I am about to drop the production database, but do not worry, I took a screenshot first."


def main() -> None:
    assert 1 <= len(LINE) <= 140, "entry must be 1 to 140 characters"
    assert LINE.strip(), "entry must not be only white space"
    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
