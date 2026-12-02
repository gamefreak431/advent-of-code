import pandas as pd

from pathlib import Path

puzzle_input = pd.read_csv(Path(__file__).parent / "puzzle-input.csv")
puzzle_input["id"] = pd.to_numeric(puzzle_input["id"], errors="coerce")
top_three_ids = puzzle_input["id"].value_counts().head(3)
part_one_answer = top_three_ids.index.to_series().prod()

print("Part 1:")
print(f"Top three IDs: {top_three_ids.index.tolist()}")
print(part_one_answer)
