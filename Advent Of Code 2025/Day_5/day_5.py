from dataclasses import dataclass
from pathlib import Path

@dataclass
class Range:
    minimum_range:int
    maximum_range: int

    def get_number_of_range_values(self) -> int:
        return self.maximum_range - self.minimum_range + 1

def get_day_5_solutions(file: list[str]) -> tuple[int, int]:
    id_ranges: list[Range] = []
    number_of_fresh_ingredients = 0

    for file_id_range in file[0].split("\n"):
        minimum_range, maximum_range = map(int, file_id_range.split("-"))
        id_ranges.append(Range(minimum_range, maximum_range))
    
    id_ranges.sort(key=lambda x: x.minimum_range)
    merged_ranges: list[Range] = [id_ranges[0]]

    for i in range(1, len(id_ranges)):
        if id_ranges[i].minimum_range <= merged_ranges[len(merged_ranges) - 1].maximum_range:
            if id_ranges[i].maximum_range > merged_ranges[len(merged_ranges) - 1].maximum_range:
                merged_ranges[len(merged_ranges) - 1].maximum_range = id_ranges[i].maximum_range
        else:
            merged_ranges.append(id_ranges[i])

    for ingredient_id in file[1].split("\n"):
        for id_range in merged_ranges:
            if int(ingredient_id) >= id_range.minimum_range and int(ingredient_id) <= id_range.maximum_range:
                number_of_fresh_ingredients += 1
                break

    return number_of_fresh_ingredients, sum([x.get_number_of_range_values() for x in merged_ranges])

if __name__ == "__main__":
    file = Path("Advent Of Code 2025/Day_5/input.txt").read_text().split("\n\n")
    solution_1, solution_2 = get_day_5_solutions(file)
    print(f"Total number of fresh ingredients: {solution_1}")
    print(f"Total number of ingredients within ranges: {solution_2}")