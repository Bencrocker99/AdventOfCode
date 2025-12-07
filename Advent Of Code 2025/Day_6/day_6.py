from pathlib import Path

def get_day_6_solutions(file: list[str]) -> tuple[int, int]:
    return get_solution_with_normal_maths(file), get_solution_with_cephalopod_maths(file)

def get_solution_with_normal_maths(file: list[str]) -> int:
    split_numbers: list[list[int]] = []
    operators: list[str] = [x.strip() for x in file[len(file) - 1].split()]

    for i in range(len(file) - 1):
        split_line = [int(x) for x in file[i].split()]
        split_numbers.append(split_line)

    number_of_problems = len(split_numbers[0])
    numbers_in_a_problem = len(split_numbers)
    total_problem_solution = 0

    for x in range(number_of_problems):
        current_problem_numbers = []
        for y in range(numbers_in_a_problem):
            current_problem_numbers.append(split_numbers[y][x])
        total_problem_solution += apply_operator_to_operands(operators[x], current_problem_numbers)

    return total_problem_solution

def get_solution_with_cephalopod_maths(file: list[str]) -> int:
    number_of_rows, number_of_columns = len(file), len(file[0])
    total_problems_solution = 0
    current_operands = []
    end_of_problem = False

    for i in range(1, number_of_columns + 1):
        if end_of_problem:
            end_of_problem = False
            continue

        current_operand_string = ""

        for j in range(number_of_rows):
            current_value = file[j][number_of_columns - i]

            if current_value.isdigit():
                current_operand_string += current_value

            elif current_value in ["*", "+"]:
                end_of_problem = True
                current_operands.append(int(current_operand_string))
                total_problems_solution += apply_operator_to_operands(current_value, current_operands)
                current_operands = []

        if not end_of_problem:
            current_operands.append(int(current_operand_string))

    return total_problems_solution

def apply_operator_to_operands(operator: str, operands: list[int]) -> int:
    running_total = operands[0]
    for i in range(1, len(operands)):
        running_total = running_total * operands[i] if operator == "*" else running_total + operands[i]
    return running_total

if __name__ == "__main__":
    file = Path("Advent Of Code 2025/Day_6/input.txt").read_text().splitlines()
    solution_1, solution_2 = get_day_6_solutions(file)
    print(f"Sum of problems solved with normal maths: {solution_1}")
    print(f"Sum of problems solved with cephalopod maths: {solution_2}")