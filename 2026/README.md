# Advent of Code 2026

The 2026 solutions use [uv](https://docs.astral.sh/uv/) for Python project and
virtual-environment management. There are no puzzle inputs or solutions here
yet; each day is ready for them to be added.

## Setup

From this directory:

```sh
uv sync
```

`uv sync` creates the local environment from `pyproject.toml` and keeps it
reproducible with `uv.lock`.

## Run a day

Each day has an `input.txt`, a `test.txt`, and a `solve.py` starter:

```sh
uv run python 01/solve.py --test --part 1
uv run python 01/solve.py --part 1
uv run python 01/solve.py --part 2
```

Replace `01` with the day you are working on. Add the example input to
`test.txt`, your puzzle input to `input.txt`, and implement the two solver
functions in that day's `solve.py`.
