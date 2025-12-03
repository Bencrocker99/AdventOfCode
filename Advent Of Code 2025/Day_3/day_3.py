from pathlib import Path

PART_A_NUMBER_OF_BATTERIES_TO_TURN_ON = 2
PART_B_NUMBER_OF_BATTERIES_TO_TURN_ON = 12

def get_day_3_solutions(file: list[str]) -> tuple[int, int]:
    part_a_maximum_joltages = []
    part_b_maximum_joltages = []

    for line in file:
        part_a_maximum_joltages.append(get_maximum_joltage(line, PART_A_NUMBER_OF_BATTERIES_TO_TURN_ON))
        part_b_maximum_joltages.append(get_maximum_joltage(line, PART_B_NUMBER_OF_BATTERIES_TO_TURN_ON))
    return sum(part_a_maximum_joltages), sum(part_b_maximum_joltages)

def get_maximum_joltage(batteries: str, number_of_batteries_turned_on: int) -> int:
    batteries_joltage_string = ""
    for i in range(1, number_of_batteries_turned_on + 1):
        highest_value = sorted(batteries[:len(batteries) - (number_of_batteries_turned_on - i)], reverse=True)[0]
        highest_value_index = batteries.index(highest_value)
        batteries_joltage_string += highest_value
        batteries = batteries[highest_value_index + 1:]
    return int(batteries_joltage_string)

if __name__ == "__main__":
    file = Path("Advent Of Code 2025/Day_3/input.txt").read_text().splitlines()
    solution_1, solution_2 = get_day_3_solutions(file)
    print(f"Maximum joltage turning on {PART_A_NUMBER_OF_BATTERIES_TO_TURN_ON} batteries: {solution_1}")
    print(f"Maximum joltage turning on {PART_B_NUMBER_OF_BATTERIES_TO_TURN_ON} batteries: {solution_2}")