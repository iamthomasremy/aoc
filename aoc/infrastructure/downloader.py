import requests
from bs4 import BeautifulSoup


class Downloader:
    BASE_URL = "https://adventofcode.com"

    def __init__(self, session_cookie: str):
        self.session_cookie = session_cookie

    def download_input(self, year: int, day: int) -> str:
        url = f"{self.BASE_URL}/{year}/day/{day}/input"
        res = requests.get(url, cookies={"session": self.session_cookie}, timeout=10)
        res.raise_for_status()
        return res.text

    def number_of_puzzles(self, year: int) -> int:
        url = f"{self.BASE_URL}/{year}"
        res = requests.get(url, timeout=10)
        res.raise_for_status()

        soup = BeautifulSoup(res.text, features="html.parser")
        days = []
        if cal := soup.find("pre", class_="calendar"):
            days = cal.find_all("a")
        return len(days)