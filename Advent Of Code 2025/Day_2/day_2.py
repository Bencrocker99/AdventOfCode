from pathlib import Path
import re

def get_day_2_solutions(id_ranges: list[str]) -> tuple[int, int]:
    invalid_ids_repeated_sequence_once, invalid_ids_repeated_sequence_any = [], []
    for id_range in id_ranges:
        first_id, last_id = map(int, id_range.split("-"))
        current_id = first_id

        while current_id <= last_id:
            current_id_length = len(str(current_id))

            for sequence_length in range(1, current_id_length // 2 + 1):

                if current_id_length % sequence_length != 0:
                    continue

                current_id_split_by_sequence_length = re.findall('[0-9]{' + str(sequence_length) + '}', str(current_id))

                if(current_id_split_by_sequence_length.count(current_id_split_by_sequence_length[0]) == len(current_id_split_by_sequence_length)):
                    invalid_ids_repeated_sequence_any.append(current_id)

                    if(current_id_length / 2 == sequence_length):
                        invalid_ids_repeated_sequence_once.append(current_id)

            current_id += 1
    return sum(set(invalid_ids_repeated_sequence_once)), sum(set(invalid_ids_repeated_sequence_any))

if __name__ == "__main__":
    id_ranges = Path("Advent Of Code 2025/Day_2/input.txt").read_text().split(",")
    solution_1, solution_2 = get_day_2_solutions(id_ranges)
    print(f"Total sum of IDs which have a sequence repeated once: {solution_1}")
    print(f"Total sum of IDs which have a sequence repeated any number of times: {solution_2}")