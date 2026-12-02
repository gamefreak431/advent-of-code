import itertools
from pathlib import Path

with open(Path(__file__).parent / "puzzle-input.txt") as file:
    puzzle_input = file.read().strip()

part_1_test_input = "roygbv"  # answer is 11
part_2_test_input = "vrvbvg"  # answer is 33


def distance_calculator(program: str, max_distance: bool = False) -> int:
    def distance_between_waypoints(start: str, destination: str) -> int:
        if start == destination:
            return 6  # distance between same waypoints is 6 (full cycle)
        start_index = waypoint_pattern.index(start)
        ordered_waypoints = (
            waypoint_pattern[start_index:] + waypoint_pattern[:start_index]
        )
        distance_between_waypoints = 0
        for waypoint in itertools.cycle(ordered_waypoints):
            if waypoint == destination:
                break
            distance_between_waypoints += 1
        return distance_between_waypoints

    def max_distance_program(program: str) -> str:
        program = "".join(sorted("r" + program, key=waypoint_pattern.index))
        max_distance_program = program[program.index("r") : program.rindex("r") + 1]
        for index in reversed(range(len(waypoint_pattern))):
            if index == 0:
                break
            if waypoint_pattern[index] not in program or waypoint_pattern[index] == "r":
                continue
            letter = waypoint_pattern[index]
            max_distance_program += program[
                program.index(letter) : program.rindex(letter) + 1
            ]
        return max_distance_program

    waypoint_pattern = ["r", "o", "y", "g", "b", "v"]
    program = program if not max_distance else max_distance_program(program)
    start_waypoint = "r" if not max_distance else program[0]
    distance = 0

    for instruction in program[0 if not max_distance else 1 :]:
        distance += distance_between_waypoints(start_waypoint, instruction)
        start_waypoint = instruction
    return distance


# Part 1
print("Part 1:")
print(distance_calculator(puzzle_input))

# Part 2
print("\nPart 2:")
print(distance_calculator(puzzle_input, max_distance=True))
