"""One-line entry: the worst advice I ever actually followed."""

from pathlib import Path

# Trimmed for rhythm: the advice, the haggle, then the delayed funeral
# lands as the final word.
LINE = (
    '"Never pay full price," Uncle said, so I haggled at the '
    "funeral home and Grandma waited till Tuesday."
)


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
