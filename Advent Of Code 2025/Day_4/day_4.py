from pathlib import Path

NUMBER_OF_ADJACENT_ROLLS_TO_BE_INACCESSIBLE = 4
number_of_rows: int = 0
number_of_columns: int = 0
grid: list[str]

def get_day_4_solutions() -> tuple[int, int]:
    global number_of_rows, number_of_columns, grid
    rolls_removed: list[tuple[int, int]] = []
    number_of_accessible_rolls_after_first_pass, number_of_total_accessible_rolls = 0, 0
    number_of_rows, number_of_columns = len(grid), len(grid[0])
    previous_number_of_rolls_removed = -1

    while previous_number_of_rolls_removed != 0:
        rolls_removed = []

        for i in range(number_of_rows):
            for j in range(number_of_columns):
                if grid[i][j] == "@" and get_number_of_adjacent_rolls(i, j) < NUMBER_OF_ADJACENT_ROLLS_TO_BE_INACCESSIBLE:
                    rolls_removed.append((i, j))

        for removed_roll_row, removed_roll_column in rolls_removed:
            grid[removed_roll_row] = grid[removed_roll_row][:removed_roll_column] + "x" + grid[removed_roll_row][removed_roll_column+1:]
        if previous_number_of_rolls_removed == -1:
            number_of_accessible_rolls_after_first_pass = len(rolls_removed)

        previous_number_of_rolls_removed = len(rolls_removed)
        number_of_total_accessible_rolls += previous_number_of_rolls_removed
    return number_of_accessible_rolls_after_first_pass, number_of_total_accessible_rolls

def get_number_of_adjacent_rolls(row_number: int, column_number: int) -> int:
    number_of_adjacent_rolls = 0
    for row in range(row_number - 1, row_number + 2):
        for column in range(column_number - 1, column_number + 2):
            if row < 0 or row >= number_of_rows or column < 0 or column >= number_of_columns:
                continue
            if grid[row][column] == "@":
                number_of_adjacent_rolls += 1
    number_of_adjacent_rolls -= 1
    return number_of_adjacent_rolls


if __name__ == "__main__":
    grid = Path("Advent Of Code 2025/Day_4/input.txt").read_text().splitlines()
    solution_1, solution_2 = get_day_4_solutions()
    print(f"Number of accessible rolls after first pass: {solution_1}")
    print(f"Total number of accessible rolls: {solution_2}")