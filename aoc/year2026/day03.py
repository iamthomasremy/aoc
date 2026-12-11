class Day03:
    """Solution for puzzle 3 of year 2026."""

    def __init__(self, raw_input: str):
        self.raw_input = raw_input
        self.parsed_input = None

    def parse_input(self):
        """
        Parses the daily input in a correct way regarding the implementation of the solution.
        Stores the parsed input in a field.
        """
        self.parsed_input = []
        for line in self.raw_input.splitlines():
            self.parsed_input.append(line.strip())

    def part1(self) -> object:
        """Returns the solution to the first part of the puzzle."""
        assert self.parsed_input is not None
        num_squares = 0
        for j, y in enumerate(self.parsed_input):
            for i, x in enumerate(y):
                if "#" == x:
                    for k, nx in enumerate(y[i + 1:], i + 1):
                        if "#" == nx:
                            if self.check_for_square(i, j, k):
                                num_squares += 1
        return num_squares


    def part2(self) -> object:
        """Returns the solution to the second part of the puzzle."""

    def check_for_square(self, base_x: int, base_y: int, new_x: int) -> bool:
        distance = new_x - base_x
        return (base_y + distance < len(self.parsed_input)
                and "#" == self.parsed_input[base_y + distance][base_x]
                and "#" == self.parsed_input[base_y + distance][new_x])