from dataclasses import dataclass


class Day03:
    """Solution for puzzle 3 of year 2026."""

    @dataclass
    class Tree:
        x: int
        y: int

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

    def part1(self) -> int:
        """Returns the solution to the first part of the puzzle."""
        assert self.parsed_input is not None
        num_squares = 0
        for j, y in enumerate(self.parsed_input):
            for i, x in enumerate(y):
                if "#" == x:
                    for k, nx in enumerate(y[i + 1:], i + 1):
                        if "#" == nx and self.check_for_aligned_square(self.Tree(i, j), k):
                            num_squares += 1
        return num_squares


    def part2(self) -> int:
        """Returns the solution to the second part of the puzzle."""
        assert self.parsed_input is not None
        num_squares = 0
        for j, y in enumerate(self.parsed_input):
            for i, x in enumerate(y):
                if "#" == x:
                    for k, nx in enumerate(y[i + 1:], i + 1):
                        if "#" == nx and self.check_for_aligned_square(self.Tree(i, j), k):
                            num_squares += 1
                    for l, ny in enumerate(self.parsed_input[j + 1:], j + 1):
                        for k, nx in enumerate(ny):
                            if "#" == nx and self.check_for_rotated_square(self.Tree(i, j), self.Tree(k, l)):
                                print(f"{i}, {j} \t {k}, {l}")
                                num_squares += 1
        return num_squares

    def check_for_aligned_square(self, tree1: Tree, nx: int) -> bool:
        distance = nx - tree1.x
        assert self.parsed_input is not None
        return (tree1.y + distance < len(self.parsed_input)
                and "#" == self.parsed_input[tree1.y + distance][tree1.x]
                and "#" == self.parsed_input[tree1.y + distance][nx])

    def check_for_rotated_square(self, tree1: Tree, tree2: Tree) -> bool:
        distance_x = tree2.x - tree1.x
        distance_y = tree2.y - tree1.y
        assert self.parsed_input is not None
        return (distance_x > 0
                and tree2.y + abs(distance_x) < len(self.parsed_input)
                and tree1.x - distance_y >= 0
                and tree2.x - distance_y >= 0
                and "#" == self.parsed_input[tree1.y + abs(distance_x)][tree1.x - distance_y]
                and "#" == self.parsed_input[tree2.y + abs(distance_x)][tree2.x - distance_y])