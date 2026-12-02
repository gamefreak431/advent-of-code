# advent-of-code

My solutions for [Advent of Code](https://adventofcode.com/), the annual puzzle event. This is a playground for practising whatever I'm learning, so expect a mix of languages and approaches.

## Layout

```
advent-of-code/
├── 2026/
│   ├── pyproject.toml      # one uv project per year
│   ├── uv.lock
│   ├── .python-version
│   ├── day-one/
│   │   ├── README.md       # puzzle description + link
│   │   ├── puzzle-input.csv
│   │   └── day-1.py        # any number of scripts, any language
│   └── day-two/
│       └── ...
└── 2027/
    └── ...
```

- **Each year** is its own [uv](https://docs.astral.sh/uv/) project. All the days in a year share one Python environment, so a package added on day one is there for day five too. Each year starts with a clean environment.
- **Each day** gets its own folder with a `README.md`. Beyond that, anything goes: Python, other languages, multiple attempts, scratch files.

## Setting up a new year

```sh
mkdir 2027 && cd 2027
uv init --bare --python 3.13 --pin-python
```

`--bare` creates just a `pyproject.toml`, with no sample code, README or git repo. `--pin-python` also writes a `.python-version` file. Then tell uv the solutions are scripts, not a package to build, by adding this to the new `pyproject.toml`:

```toml
[tool.uv]
package = false
```

Add packages as you need them, from anywhere inside the year folder:

```sh
uv add pandas
```

## Setting up a new day

1. Create the folder: `mkdir 2027/day-two`
2. Add a `README.md` with the puzzle title, a link to the puzzle and its description (see [2026/day-one/README.md](2026/day-one/README.md)):

   ```markdown
   # Day 2: Puzzle Title

   > Puzzle source: [Advent of Code 2027 — Day 2](https://adventofcode.com/2027/day/2)

   Puzzle description...
   ```

3. Save the puzzle input in the folder.
4. Write solutions however you like.

## Running solutions

Python scripts run in the year's environment, from the year folder or the day folder:

```sh
cd 2026
uv run day-one/day-1.py
```

To make a script find its input wherever it's run from, build the path from the script's own folder:

```python
from pathlib import Path
puzzle_input = Path(__file__).parent / "puzzle-input.csv"
```

Scripts in other languages run with that language's usual tools.
