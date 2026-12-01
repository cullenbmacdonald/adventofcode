from __future__ import annotations

from pathlib import Path

Grid = list[list[str]]
Coordinate = tuple[int, int]


def read_text(file_path: str | Path) -> str:
    return Path(file_path).read_text()


def read_lines(file_path: str | Path) -> list[str]:
    return Path(file_path).read_text().splitlines()


def read_grid(file_path: str | Path) -> Grid:
    return [list(line) for line in read_lines(file_path)]


def in_bounds(index: Coordinate, grid: list[list[object]]) -> bool:
    x, y = index
    return bool(grid) and 0 <= y < len(grid) and 0 <= x < len(grid[0])
