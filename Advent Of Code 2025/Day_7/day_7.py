from collections import defaultdict
from pathlib import Path

grid: list[str] = []
number_of_rows = 0
number_of_columns = 0
checked_coordinates: list[tuple[int, int]] = []
split_coordinates: list[tuple[int, int]] = []
number_of_timelines_from_coordinate: defaultdict[tuple[int, int], int] = defaultdict()

def get_day_7_solutions() -> tuple[int, int]:
    global number_of_rows, number_of_columns, checked_coordinates
    number_of_rows, number_of_columns = len(grid), len(grid[0])
    starting_column_index = grid[0].index("S")
    get_split_coordinates(0, starting_column_index)
    checked_coordinates = []
    number_of_timelines = get_number_of_possible_timelines(0, starting_column_index)
    return len(split_coordinates), number_of_timelines

def get_split_coordinates(row_index: int, column_index: int) -> int:
    global split_coordinates, checked_coordinates

    if (row_index, column_index) in checked_coordinates:
        return

    checked_coordinates.append((row_index, column_index))
    if row_index + 1 >= number_of_rows:
        return

    if grid[row_index + 1][column_index] == "^":
        split_coordinates.append((row_index + 1, column_index))
        get_split_coordinates(row_index + 1, column_index - 1)
        get_split_coordinates(row_index + 1, column_index + 1)
        return

    get_split_coordinates(row_index + 1, column_index)

def get_number_of_possible_timelines(row_index: int, column_index: int):
    global number_of_timelines_from_coordinate

    if (row_index, column_index) in number_of_timelines_from_coordinate:
        return number_of_timelines_from_coordinate[(row_index, column_index)]

    if row_index + 1 >= number_of_rows:
        return 1

    if grid[row_index + 1][column_index] == "^":
        number_of_timelines_from_coordinate[(row_index, column_index)] = (get_number_of_possible_timelines(row_index + 1, column_index - 1) +
                                                                          get_number_of_possible_timelines(row_index + 1, column_index + 1))
        return number_of_timelines_from_coordinate[(row_index, column_index)]

    return get_number_of_possible_timelines(row_index + 1, column_index)

if __name__ == "__main__":
    grid = Path("Advent Of Code 2025/Day_7/input.txt").read_text().splitlines()
    solution_1, solution_2 = get_day_7_solutions()
    print(f"Total number of splits {solution_1}")
    print(f"Total number of timelines {solution_2}")