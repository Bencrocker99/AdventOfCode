import math
from pathlib import Path

def get_day_1_solutions(file: list[str]) -> tuple[int, int]:
    id_counts: dict[int, int] = {}
    for line in map(int, file):
        id_counts[line] = id_counts.get(line, 0) + 1
    sorted_ids = sorted(id_counts.items(), key=lambda item: item[1], reverse=True)
    return math.prod(id[0] for id in sorted_ids[:3]), math.prod(id[0] for id in sorted_ids[-3:])

if __name__ == "__main__":
    file = Path("Advent Of Code 2026/Day_1/input.txt").read_text().splitlines()
    solution_1, solution_2 = get_day_1_solutions(file)
    print(f"Product of 3 most common IDs: {solution_1}")
    print(f"Product of 3 most rare IDs: {solution_2}")