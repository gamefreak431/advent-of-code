from pathlib import Path

with open(Path(__file__).parent / "puzzle-input.txt") as file:
    puzzle_input = file.read().splitlines()


def test_file(test_number: int) -> list[str]:
    with open(Path(__file__).parent / f"test-input-{test_number}.txt") as file:
        return file.read().splitlines()


def count_trees_in_rows(input: list[str]) -> list[list[int]]:
    forest = []

    for row in input:
        x_distance_to_next_tree = []
        distance_to_next_tree = 1
        tree_found = False
        tree_found_index = 0

        for land in row:
            is_tree = land == "#"
            x_distance_to_next_tree.append(0)

            if is_tree and not tree_found:
                tree_found = True
                tree_found_index = len(x_distance_to_next_tree) - 1

            if not is_tree and tree_found:
                distance_to_next_tree += 1

            if is_tree and tree_found:
                x_distance_to_next_tree[tree_found_index] = distance_to_next_tree
                tree_found_index = len(x_distance_to_next_tree) - 1
                distance_to_next_tree = 1

        forest.append(x_distance_to_next_tree)

    return forest


def count_squares(forest: list[list[int]]) -> int:
    squares = 0

    for row_index, row in enumerate(forest):
        for col_index, distance in enumerate(row):
            if distance == 0:
                continue
            try:
                if forest[row_index + distance][col_index] == distance:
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
test_input = test_file(2)
test_forest = count_trees_in_rows(test_input)
test_squares = count_squares(test_forest)
print("Test:")
for row in test_forest:
    print(row)
print(f"Squares: {test_squares}")

# Part 1
print("Part 1:")
forest = count_trees_in_rows(puzzle_input)
squares = count_squares(forest)
print(f"Squares: {squares}")
