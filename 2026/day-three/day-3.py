from pathlib import Path

with open(Path(__file__).parent / "puzzle-input.txt") as file:
    puzzle_input = file.read().splitlines()


def test_file(test_number: int) -> list[str]:
    with open(Path(__file__).parent / f"test-input-{test_number}.txt") as file:
        return file.read().splitlines()


def bool_forest(puzzle_input: list[str]) -> list[list[bool]]:
    return [[land == "#" for land in row] for row in puzzle_input]


def find_squares(bool_forest: list[list[bool]]) -> int:
    squares = 0

    for row_index in range(len(bool_forest)):
        if not any(bool_forest[row_index]):
            continue
        if row_index == len(bool_forest) - 1:
            break

        all_trees_in_row = [
            idx for idx, tree in enumerate(bool_forest[row_index]) if tree
        ]

        for offset, outer_idx in enumerate(all_trees_in_row[:-1]):
            for inner_idx in all_trees_in_row[offset + 1 :]:
                bottom_row = row_index + (inner_idx - outer_idx)
                try:
                    is_square = (
                        bool_forest[bottom_row][outer_idx]
                        and bool_forest[bottom_row][inner_idx]
                    )
                    if is_square:
                        squares += 1
                except IndexError:
                    continue

    return squares


# Test
"""
test-input-1 = 1 Square
test-input-2 = 2 Squares
test-input-3 = 5 Squares
test-input-4 = 30 Squares
"""
test_input = test_file(3)
test_forest = bool_forest(test_input)
test_squares = find_squares(test_forest)
print(f"Test: {test_squares}")


# Part 1
forest = bool_forest(puzzle_input)
squares = find_squares(forest)
print(f"Part 1: {squares}")
