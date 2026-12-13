from dataclasses import dataclass
from pathlib import Path


def get_day_4_solutions(file: str) -> tuple[int, int]:
    total_required_instructions, total_required_instructions_for_long_barcode = 0, 0

    for line in file.splitlines():
        for i in range(1, len(line) + 1):
            if sequence_is_repeated_pattern(list(line[:i]), list(line)):
                total_required_instructions += i
                break

    long_barcode = file.replace("\n", "")

    for i in range(1, len(long_barcode) + 1):
        if sequence_is_repeated_pattern(list(long_barcode[:i]), list(long_barcode)):
            total_required_instructions_for_long_barcode = i
            break

    return total_required_instructions, total_required_instructions_for_long_barcode


def sequence_is_repeated_pattern(pattern: list[str], sequence: list[str]) -> bool:
    for i in range(len(sequence)):
        if sequence[i] == "?":
            continue
        
        pattern_index = i % len(pattern) # Pattern index corresponding to current sequence index

        if pattern[pattern_index] == "?":
            pattern[pattern_index] = sequence[i]
            continue

        if sequence[i] != pattern[pattern_index]:
            return False

    return True


if __name__ == "__main__":
    file = Path("Advent Of Code 2026/Day_4/input.txt").read_text()
    solution_1, solution_2 = get_day_4_solutions(file)
    print(f"Total number of instructions: {solution_1}")
    print(f"Total number of instructions for long barcode: {solution_2}")