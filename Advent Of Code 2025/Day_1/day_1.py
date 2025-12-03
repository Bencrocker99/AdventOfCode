from pathlib import Path

STARTING_DIAL_VALUE = 50
NUMBER_OF_DIAL_VALUES = 100

def get_day_1_solutions(file: list[str]) -> tuple[int, int]:
    current_value = STARTING_DIAL_VALUE
    number_of_times_ending_at_0 = 0
    number_of_times_pointing_at_0 = 0

    for line in file:
        turning_right = line.startswith("R")
        turning_value = int(line[1:])
        number_of_times_pointing_at_0 += turning_value // NUMBER_OF_DIAL_VALUES
        capped_turning_value = turning_value % NUMBER_OF_DIAL_VALUES

        if not turning_right:
            capped_turning_value = capped_turning_value * -1

        if  (current_value + capped_turning_value <= 0 or current_value + capped_turning_value >= NUMBER_OF_DIAL_VALUES) and current_value != 0:
            number_of_times_pointing_at_0 += 1

        current_value = (current_value + capped_turning_value) % NUMBER_OF_DIAL_VALUES

        if current_value == 0:
            number_of_times_ending_at_0 = number_of_times_ending_at_0 + 1

    return number_of_times_ending_at_0, number_of_times_pointing_at_0

if __name__ == "__main__":
    file = Path("Advent Of Code 2025/Day_1/input.txt").read_text().splitlines()
    solution_1, solution_2 = get_day_1_solutions(file)
    print(f"Total number of times dial ends at 0: {solution_1}")
    print(f"Total number of times dial points at 0: {solution_2}")