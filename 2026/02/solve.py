from __future__ import annotations

import argparse
from collections import defaultdict
from pathlib import Path

DAY_DIR = Path(__file__).parent


class Waypoints:
    WAYPOINTS = list("roygbv")

    def __init__(self):
        self.current = 0

    def __iter__(self):
        return self

    def __next__(self):
        ret = self.WAYPOINTS[self.current]
        if self.current == len(self.WAYPOINTS) - 1:
            self.current = 0
        else:
            self.current += 1

        return ret


def read_input(use_test: bool) -> list[str]:
    """Read the selected input file without changing its contents."""
    filename = "test.txt" if use_test else "input.txt"
    return list((DAY_DIR / filename).read_text().strip())


def solve_part_1(program: str) -> int | str:
    """Return the answer for part 1."""
    steps_taken = 0
    curr = 0
    waypoints = Waypoints()

    for waypoint in waypoints:
        if program[curr] == waypoint and steps_taken != 0:
            curr += 1
            if curr == len(program):
                break
        steps_taken += 1

    return steps_taken


def solve_part_2(program: list[str]) -> int | str:
    """Return the answer for part 2."""

    return max(
        [
            __get_rearranged_program_for_start(waypoint, program)[0]
            for waypoint in list("roygbv")
        ]
    )


def __get_rearranged_program_for_start(
    start: str, program: list[str]
) -> (int, list[str]):
    WAYPOINTS = "roygbv"

    step_counts = defaultdict(int)
    for step in program:
        step_counts[step] += 1

    curr = start

    # dont forget to decrement the start we already used for the new program
    step_counts[curr] -= 1
    new_program = curr

    while sum(step_counts.values()) > 0:
        next = WAYPOINTS.index(curr)
        while next >= 0:
            waypoint = WAYPOINTS[next]
            if step_counts[waypoint] > 0:
                new_program += waypoint
                step_counts[waypoint] -= 1
                break
            if next == 0:
                next = 5
            else:
                next -= 1
    return solve_part_1(new_program), new_program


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
