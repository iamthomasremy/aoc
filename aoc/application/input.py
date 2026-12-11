class InputService:
    def __init__(self, downloader, input_store):
        self.downloader = downloader
        self.input_store = input_store

    def get_input(self, year: int, day: int) -> str:
        if self.input_store.exists(year, day):
            return self.input_store.read(year, day)

        raw_input = self.downloader.download_input(year, day)
        self.input_store.write(year, day, raw_input)
        return raw_input