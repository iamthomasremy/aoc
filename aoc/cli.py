import argparse
import os
import pathlib

import aoc.core.solutions
from aoc.application.input import InputService
from aoc.infrastructure.downloader import Downloader
from aoc.infrastructure.input_store import InputStore
from aoc.infrastructure.solution_store import SolutionStore

AOC_SESSION = os.getenv("AOC_SESSION")
assert AOC_SESSION is not None, "AOC_SESSION environment variable not set."

def run_handler(args):
    solution_store = SolutionStore("aoc", "tests", "templates")
    input_store = InputStore("inputs")
    downloader = Downloader(AOC_SESSION)
    input_service = InputService(downloader, input_store)
    if not args.year and not args.day:
        year, day = solution_store.get_in_progress()
    else:
        year, day = args.year, args.day
    DayImpl = aoc.core.solutions.load(year, day)
    i = DayImpl(input_service.get_input(year, day))
    i.parse_input()
    print(f"***** Advent of Code {year}: day {day} *****")
    print(f"Part One: {i.part1()}\nPart Two: {i.part2()}")

def new_handler(args):
    solution_store = SolutionStore("aoc", "tests", "templates")
    solution_store.create(int(args.year), int(args.day))

def download_handler(args):
    pass

def main():
    parser = argparse.ArgumentParser(prog="aoc")
    subparsers = parser.add_subparsers(title="commands", description="Available commands")

    common_parser = argparse.ArgumentParser(add_help=False)
    common_parser.add_argument("--year", "-y", type=int)
    common_parser.add_argument("--day", "-d", type=int)

    aoc_run_parser = subparsers.add_parser("run", help="Run the solutions.", parents=[common_parser])
    aoc_run_parser.set_defaults(handler=run_handler)
    aoc_new_parser = subparsers.add_parser("new", help="Create the files to solve a new puzzle.", parents=[common_parser])
    aoc_new_parser.set_defaults(handler=new_handler)
    aoc_download_parser = subparsers.add_parser("download", help="Download the input files.", parents=[common_parser])
    aoc_download_parser.set_defaults(handler=download_handler)

    args = parser.parse_args()
    args.handler(args)

def temp():
    downloader = Downloader(AOC_SESSION)
    latest_sol = aoc.core.solutions.get_in_progress_solution(pathlib.Path("/Users/tremy/Code/aoc"))
    daily_input = downloader.download_input(*latest_sol)
    day = aoc.core.solutions.load(*latest_sol)
    sol = day(daily_input)
    sol.parse_input()
    print(f"Part One: {sol.part1()}\nPart Two: {sol.part2()}")


if __name__ == "__main__":
    main()