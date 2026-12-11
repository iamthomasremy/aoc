from typing import Protocol


class Day(Protocol):
    def parse_input(self):
        ...

    def part1(self) -> object:
        ...

    def part2(self) -> object:
        ...