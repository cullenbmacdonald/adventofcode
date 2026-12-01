from __future__ import annotations

import argparse
from pathlib import Path

DAY_DIR = Path(__file__).parent


def read_input(use_test: bool) -> str:
    """Read the selected input file without changing its contents."""
    filename = "test.txt" if use_test else "input.txt"
    return (DAY_DIR / filename).read_text()


def solve_part_1(data: str) -> int | str:
    """Return the answer for part 1."""
    raise NotImplementedError("Implement part 1")


def solve_part_2(data: str) -> int | str:
    """Return the answer for part 2."""
    raise NotImplementedError("Implement part 2")


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Advent of Code 2026 solver")
    parser.add_argument(
        "--test",
        action="store_true",
        help="Use test.txt instead of input.txt.",
    )
    parser.add_argument(
        "--part",
        type=int,
        choices=(1, 2),
        required=True,
        help="Puzzle part to run.",
    )
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    data = read_input(args.test)
    solver = solve_part_1 if args.part == 1 else solve_part_2
    result = solver(data)
    print(result)


if __name__ == "__main__":
    main()
