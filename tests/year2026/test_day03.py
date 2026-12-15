from aoc.year2026.day03 import Day03


def test_day3_part1():
    day3 = Day03("""#...#
.....
.....
.....
#...#""")
    day3.parse_input()
    assert day3.part1() == 1

def test_day3_part2():
    day3 = Day03("""#######
#######
#######
#######
#######
#######
#######""")
    day3.parse_input()
    assert day3.part2() == 196