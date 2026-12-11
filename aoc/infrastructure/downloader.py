import requests


class Downloader:
    BASE_URL = "https://adventofcode.com"

    def __init__(self, session_cookie: str):
        self.session_cookie = session_cookie

    def download_input(self, year: int, day: int) -> str:
        url = f"{self.BASE_URL}/{year}/day/{day}/input"
        res = requests.get(url, cookies={"session": self.session_cookie}, timeout=10)
        res.raise_for_status()
        return res.text