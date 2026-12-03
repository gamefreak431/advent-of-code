from pathlib import Path

with open(Path(__file__).parent / "puzzle-input.txt") as file:
    puzzle_input = file.read().splitlines()

squares = 0

forest = []

for row in puzzle_input:
    x_distance_to_next_tree = []
    distance_to_next_tree = 0
    tree_found = False
    tree_found_index = 0

    for index, tree in enumerate(row):
        is_tree = tree == "#"
        x_distance_to_next_tree.append(0)

        if is_tree and not tree_found:
            tree_found = True
            tree_found_index = len(x_distance_to_next_tree) - 1

        if not is_tree and tree_found:
            distance_to_next_tree += 1

        if is_tree and tree_found:
            x_distance_to_next_tree[tree_found_index] = distance_to_next_tree
            tree_found_index = len(x_distance_to_next_tree) - 1
            distance_to_next_tree = 0

    forest.append(x_distance_to_next_tree)

# Test
print("Test:")
print(f"Length of first row: {len(forest[0])}")
row_set = set(forest[0])
print(forest[0])

# Part 1
# print("Part 1:")
# print(squares)
