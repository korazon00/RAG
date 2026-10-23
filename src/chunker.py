
class Chunk():
    def __init__(
        self,
        content: str,
        file_path: str,
        start: int,
        end: int
    ):
        self.content = content
        self.file_path = file_path
        self.start = start
        self.end = end