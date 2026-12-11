import os
from pathlib import Path

from jinja2 import Environment, FileSystemLoader

from aoc.infrastructure.file_store import get_project_root


class SolutionStore:
    def __init__(self, src_dir: str, tests_dir: str, template_dir: str):
        self.src_dir = get_project_root() / src_dir
        self.tests_dir = get_project_root() / tests_dir
        self.template_dir = get_project_root() / template_dir

        self.jinja_env = Environment(loader=FileSystemLoader(self.template_dir))

    def get_path(self, year: int, day: int) -> dict[str, Path]:
        return {
            "src": self.src_dir / f"year{year:04d}" / f"day{day:02d}.py",
            "tests": self.tests_dir / f"year{year:04d}" / f"test_day{day:02d}.py"
        }

    def exists(self, year: int, day: int) -> dict[str, bool]:
        paths = self.get_path(year, day)
        return {
            "src": paths["src"].is_file(),
            "tests": paths["tests"].is_file()
        }

    def create(self, year: int, day: int):
        paths = self.get_path(year, day)
        for f in paths.values():
            f.parent.mkdir(parents=True, exist_ok=True)

        files_content = {
            "src": self.jinja_env.get_template("day.py.jinja").render(year=year, day=day),
            "tests": self.jinja_env.get_template("test_day.py.jinja").render(year=year, day=day)
        }

        for k, s in self.exists(year, day).items():
            if not s:
                paths[k].write_text(files_content[k], encoding="utf-8")

    def get_in_progress(self) -> tuple[int, int]:
        solution_files = self.src_dir.glob("year20??/day??.py")
        solution_files_mtime = [(fp, os.path.getmtime(fp)) for fp in solution_files]
        in_progress_file = max(solution_files_mtime, key=lambda x: x[1])[0]
        return int(in_progress_file.parts[-2][-4:]), int(in_progress_file.stem[-2:])