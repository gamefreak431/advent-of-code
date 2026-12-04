from pathlib import Path

with open(Path(__file__).parent / "puzzle-input.txt") as file:
    puzzle_input = file.read().splitlines()


def test_file(test_number: int) -> list[str]:
    with open(Path(__file__).parent / f"test-input-{test_number}.txt") as file:
        return file.read().splitlines()


def bool_forest(puzzle_input: list[str]) -> list[list[bool]]:
    return [[land == "#" for land in row] for row in puzzle_input]


def row_tree_index(row: list[bool]) -> list[list[int]]:
    return [idx for idx, tree in enumerate(row) if tree]


def grid_find_squares(bool_forest: list[list[bool]]) -> int:
    squares = 0

    for row_index in range(len(bool_forest) - 1):
        if not any(bool_forest[row_index]):
            continue

        all_trees_in_row = row_tree_index(bool_forest[row_index])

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


def rotate_find_squares(bool_forest: list[list[bool]]) -> int:
    squares = 0

    for row_index in range(len(bool_forest)):
        if not any(bool_forest[row_index]):
            continue
        if row_index == len(bool_forest) - 1:
            break

        all_trees_in_row = row_tree_index(bool_forest[row_index])

        for top in all_trees_in_row:
            rows_below = len(bool_forest) - row_index - 1
            while rows_below > 1:
                for y_offset in range(1, rows_below):
                    x_offset = rows_below - y_offset
                    if top - x_offset < 0 or top + y_offset >= len(
                        bool_forest[row_index]
                    ):
                        continue

                    left = bool_forest[row_index + y_offset][top - x_offset]
                    right = bool_forest[row_index + x_offset][top + y_offset]
                    bottom = bool_forest[row_index + x_offset + y_offset][
                        top + y_offset - x_offset
                    ]
                    is_square = left and right and bottom
                    if is_square:
                        squares += 1
                rows_below -= 1

    return squares


# Test
"""
Part One: Grid
test-input-1 = 1 Square
test-input-2 = 2 Squares
test-input-3 = 5 Squares
test-input-4 = 30 Squares

Part Two: Rotate
test-input-5 = 1 Square
test-input-6 = 1 Square
test-input-7 = 6 Squares
test-input-8 = 6 Squares
test-input-9 = 5 Squares
"""


def test_part_one() -> None:
    print("Part One: Grid")
    tests = 4
    offset = 1
    for test in range(offset, offset + tests):
        test_input = test_file(test)
        test_forest = bool_forest(test_input)
        test_squares_grid = grid_find_squares(test_forest)
        print(f"Test {test}: {test_squares_grid}")


def test_part_two() -> None:
    print("Part Two: Rotate")
    tests = 5
    offset = 5
    for test in range(offset, offset + tests):
        test_input = test_file(test)
        test_forest = bool_forest(test_input)
        test_squares_grid = grid_find_squares(test_forest)
        test_squares_rotate = rotate_find_squares(test_forest) + test_squares_grid
        print(f"Test {test}: {test_squares_rotate}")


test_part_one()
test_part_two()

# Part 1
forest = bool_forest(puzzle_input)
grid = grid_find_squares(forest)
rotate = rotate_find_squares(forest) + grid
print(f"Part 1: {grid}")
print(f"Part 2: {rotate}")
