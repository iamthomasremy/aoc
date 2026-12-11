from aoc.year2026.day01 import Day01


def test_parsing():
    raw_test_input = """57
57
55
57
76
78
57
45
43
78
43
76
43
78
57
45
57
76
43
43
76"""
    solution = Day01(raw_test_input)
    solution.parse_input()
    assert solution.parsed_input[:3] == [57, 57, 55]

def test_part1():
    solution = Day01("")
    solution.parsed_input = [57, 57, 55, 57, 76, 78, 57, 45, 43, 78, 43, 76, 43, 78, 57, 45, 76, 43, 43, 76]
    assert solution.part1() == 186276