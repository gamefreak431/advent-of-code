from pathlib import Path

with open(Path(__file__).parent / "puzzle-input.txt") as file:
    puzzle_input = file.read().splitlines()


colours = ["r", "o", "y", "g", "b", "v"]
instructions = 0

for barcode in puzzle_input:
    if all(char != "?" for char in barcode):
        continue
    barcode_set = set(barcode)
    if len(barcode_set) == 1 and barcode_set[0] == "?":
        instructions += 1
