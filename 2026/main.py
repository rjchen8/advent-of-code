from pathlib import Path

import importlib
import sys


def main():
    if len(sys.argv) != 3:
        print("Usage: python3 main.py <day> <part>")

    day = sys.argv[1]
    part = sys.argv[2]

    try:
        module = importlib.import_module(f"day{day}.part{part}")
    except ImportError:
        print(
            f"Error while trying to import module for day {day} part {part}. Does the module exist?"
        )
        sys.exit(1)

    solve_fn = getattr(module, "solve", None)
    if not solve_fn:
        print(f"Solve function not found for day {day} part {part}.")

    input: list[str] = Path(f"day{day}/input{part}.txt").read_text("utf-8").splitlines()
    if not input:
        print(f"Input file for day {day} part {part} missing or empty!")
        sys.exit(1)

    result = solve_fn(input)
    print(result)


if __name__ == "__main__":
    main()
