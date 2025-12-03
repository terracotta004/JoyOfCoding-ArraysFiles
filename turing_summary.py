# turing_summary.py
# Made with ChatGPT Codex on 12/2/2025. https://chatgpt.com/codex

"""Summarize the contents of turing.txt by printing the first and last two lines.
"""

FILENAME = "turing.txt"


def load_lines(path: str) -> list[str]:
    """Return a list containing each line from the file located at path."""
    with open(path, encoding="utf-8") as file:
        return [line.rstrip("\n") for line in file]


def print_edges_and_count(lines: list[str]) -> None:
    """Print first two lines, last two lines, and the total line count."""
    if not lines:
        print("No lines found in the file.")
        return

    print("First two lines:")
    for line in lines[:2]:
        print(line)

    print("Last two lines:")
    for line in lines[-2:]:
        print(line)

    print(f"Total lines: {len(lines)}")


def main() -> None:
    lines = load_lines(FILENAME)
    print_edges_and_count(lines)


if __name__ == "__main__":
    main()