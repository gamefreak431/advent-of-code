import itertools
from pathlib import Path

with open(Path(__file__).parent / "puzzle-input.txt") as file:
    puzzle_input = file.read().strip()

test_input = "roygbv"  # answer is 11


def distance_calculator(start_waypoint: str) -> int:
    def distance_between_waypoints(start: str, destination: str) -> int:
        if start == destination:
            return 6  # distance between same waypoints is 6 (full cycle)

        waypoint_pattern = ["r", "o", "y", "g", "b", "v"]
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

    distance = 0
    for instruction in puzzle_input:
        distance += distance_between_waypoints(start_waypoint, instruction)
        start_waypoint = instruction
    return distance


# Part 1
print("Part 1:")
print(distance_calculator("r"))
