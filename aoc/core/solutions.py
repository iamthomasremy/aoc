import importlib

from aoc.core.day import Day


def load(year: int, day: int) -> Day:
    """Returns the solution class for the given year and day."""
    module_name = f"aoc.year{year:04d}.day{day:02d}"
    try:
        module = importlib.import_module(module_name)
    except ModuleNotFoundError as e:
        if e.name == module_name:
            raise RuntimeError from e
        raise

    class_name = f"Day{day:02d}"
    implementation = getattr(module, class_name)
    return implementation