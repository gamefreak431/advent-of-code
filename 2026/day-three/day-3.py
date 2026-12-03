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

    for row_index, row in enumerate(bool_forest):
        distance_to_next_tree = 1
        tree_found = False
        for col_index, is_tree in enumerate(row):
            if not is_tree and not tree_found:
                continue

            if is_tree and not tree_found:
                tree_found = True
                continue

            if not is_tree and tree_found:
                distance_to_next_tree += 1
                continue

            try:
                is_square = (
                    bool_forest[row_index + distance_to_next_tree][col_index]
                    and bool_forest[row_index + distance_to_next_tree][
                        col_index - distance_to_next_tree
                    ]
                )
                if is_square:
                    squares += 1
                distance_to_next_tree = 1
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
