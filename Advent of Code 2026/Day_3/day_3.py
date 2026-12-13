from dataclasses import dataclass
from pathlib import Path

TREE_SYMBOL = "#"

@dataclass(frozen=True)
class Coordinate:
    x: int
    y: int

    def __add__(a: Coordinate, b: Coordinate):
        return Coordinate(a.x + b.x, a.y + b.y)
    
    def __sub__(a: Coordinate, b: Coordinate):
        return Coordinate(a.x - b.x, a.y - b.y)


number_of_rows: int = 0
number_of_columns: int = 0
grid: dict[Coordinate, str] = {}


def get_day_3_solutions(file: list[str]) -> tuple[int, int]:
    global number_of_rows, number_of_columns, grid
    number_of_rows, number_of_columns = len(file), len(file[0])

    grid = {
        Coordinate(x, y): char
        for y, line in enumerate(file)
        for x, char in enumerate(line)
    }

    number_of_squares, number_of_squares_including_rotations = 0, 0

    for top_left_point in grid.keys():
        if grid[top_left_point] == TREE_SYMBOL:
            trees_southeast_of_coordinate = get_all_trees_southeast_of_coordinate(top_left_point)
            if not trees_southeast_of_coordinate:
                continue

            for top_right_point in trees_southeast_of_coordinate:
                if is_a_square(top_left_point, top_right_point):
                    number_of_squares_including_rotations += 1

                    if top_left_point.y == top_right_point.y:
                        number_of_squares += 1

    return number_of_squares, number_of_squares_including_rotations


def get_all_trees_southeast_of_coordinate(start_coordinate: Coordinate) -> list[Coordinate]:
    """ Returns list of all coordinates with the same/higher x value and higher y value """
    trees_southeast_of_coordinate = []
    for x in range(start_coordinate.x + 1, number_of_columns):
        for y in range(start_coordinate.y, number_of_rows):
            if grid[Coordinate(x, y)] == TREE_SYMBOL:
                trees_southeast_of_coordinate.append(Coordinate(x, y))

    return trees_southeast_of_coordinate


def is_a_square(top_left_point: Coordinate, top_right_point: Coordinate) -> bool:
    edge_vector = top_right_point - top_left_point
    clockwise_rotated_vector = Coordinate(edge_vector.y, - edge_vector.x)
    bottom_left_point = top_left_point + clockwise_rotated_vector
    bottom_right_point = bottom_left_point + edge_vector

    if not is_in_bounds_coordinate(bottom_left_point) or not is_in_bounds_coordinate(bottom_right_point):
        return False

    return grid[bottom_left_point] == TREE_SYMBOL and grid[bottom_right_point] == TREE_SYMBOL


def is_in_bounds_coordinate(coordinate: Coordinate) -> bool:
    return coordinate.x >= 0 and coordinate.x < number_of_columns and coordinate.y >= 0 and coordinate.y < number_of_rows


if __name__ == "__main__":
    file = Path("Advent Of Code 2026/Day_3/input.txt").read_text().splitlines()
    solution_1, solution_2 = get_day_3_solutions(file)
    print(f"Number of squares: {solution_1}")
    print(f"Number of squares including rotations: {solution_2}")