import math
from collections import Counter


class Day01:
    """Solution for puzzle 1 of year 2026."""

    def __init__(self, raw_input: str):
        self.raw_input = raw_input
        self.parsed_input = None

    def parse_input(self):
        """
        Parses the daily input in a correct way regarding the implementation of the solution.
        Stores the parsed input in a field.
        """
        self.parsed_input = []
        for l in self.raw_input.splitlines():
            self.parsed_input.append(int(l))

    def part1(self) -> int:
        """Returns the solution to the first part of the puzzle."""
        id_counter = Counter(self.parsed_input)
        return math.prod([container_id for container_id, _ in id_counter.most_common(3)])

    def part2(self) -> int:
        """Returns the solution to the second part of the puzzle."""
        id_counter = Counter(self.parsed_input)
        return math.prod([container_id for container_id, _ in id_counter.most_common()[-3:]])

if __name__ == "__main__":
    import pathlib
    SCRIPT = pathlib.Path(__file__)
    SCRIPT_DIR = SCRIPT.parent
    PROJECT_DIR = SCRIPT_DIR.parent.parent
    DATA_DIR = PROJECT_DIR / "inputs" / SCRIPT_DIR.name
    DATA_FILE = DATA_DIR / SCRIPT.with_suffix(".txt").name

    with open(DATA_FILE) as f:
        raw_input = f.read()
    solution = Day01(raw_input)
    solution.parse_input()
    part1_result = solution.part1()
    part2_result = solution.part2()
    print(f"Part 1: {part1_result}\nPart 2: {part2_result}")