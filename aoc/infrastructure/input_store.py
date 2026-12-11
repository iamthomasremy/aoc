from pathlib import Path

from aoc.infrastructure.file_store import get_project_root


class InputStore:
    def __init__(self, data_dir: str):
        self.data_dir = get_project_root() / data_dir

    def get_path(self, year: int, day: int) -> Path:
        return self.data_dir / f"year{year:04d}" / f"day{day:02d}.txt"

    def exists(self, year: int, day: int) -> bool:
        return self.get_path(year, day).is_file()

    def read(self, year: int, day: int) -> str:
        path = self.get_path(year, day)
        return path.read_text(encoding="utf-8")

    def write(self, year: int, day: int, content: str):
        path = self.get_path(year, day)
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(content, encoding="utf-8")