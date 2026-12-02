from collections import Counter
import re
import math
from pathlib import Path

WAYPOINT_ORDER = "roygbv"

def get_day_2_solutions(file: list[str]) -> tuple[int, int]:
    rearranged_program = get_longest_program(waypoint_counts = Counter(file[0]))

    return get_total_distance_travelled(file[0]), get_total_distance_travelled(rearranged_program)

def get_longest_program(waypoint_counts: Counter[str]) -> str:
    rearranged_program = ""
    current_waypoint = "r"

    while waypoint_counts:
        furthest_waypoint = max(
            waypoint_counts,
            key = lambda waypoint: get_distance_to_waypoint(current_waypoint, waypoint)
        )
        current_waypoint = furthest_waypoint
        rearranged_program += current_waypoint * waypoint_counts.pop(current_waypoint)

    return rearranged_program

def get_total_distance_travelled(instructions: str) -> int:
    current_waypoint = "r"
    total_distance = 0

    for waypoint in instructions:
        total_distance += get_distance_to_waypoint(current_waypoint, waypoint)
        current_waypoint = waypoint

    return total_distance

def get_distance_to_waypoint(current_waypoint: str, next_waypoint: str) -> int:
    if next_waypoint == current_waypoint:
        return len(WAYPOINT_ORDER)
    else:
        current_waypoint_index = WAYPOINT_ORDER.index(current_waypoint)
        waypoint_index = WAYPOINT_ORDER.index(next_waypoint)
        if waypoint_index > current_waypoint_index:
            return waypoint_index - current_waypoint_index
        else:
            return len(WAYPOINT_ORDER) - current_waypoint_index + waypoint_index


if __name__ == "__main__":
    file = Path("Advent Of Code 2026/Day_2/input.txt").read_text().splitlines()
    solution_1, solution_2 = get_day_2_solutions(file)
    print(f"Distance travelled: {solution_1}")
    print(f"Distance travelled with rearranged program: {solution_2}")