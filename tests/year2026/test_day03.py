from aoc.year2026.day03 import Day03


def test_day3():
    day3 = Day03("""#######
#######
#######
#######
#######
#######
#######""")
    day3.parse_input()
    assert day3.part2() == 5