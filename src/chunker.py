from pathlib import Path
from typing import List
from tqdm import tqdm


class Chunk():
    def __init__(
        self,
        content: str,
        file_path: str,
        first_character_index: int,
        last_character_index: int
    ):
        self.content = content
        self.file_path = file_path
        self.first_character_index = first_character_index
        self.last_character_index = last_character_index


class Splitter():
    def __init__(self, max_chunk_size: int):
        self.max_chunk_size = max_chunk_size

    def text_splitter(self, content: str, file_path: Path) -> List[Chunk]:

        chunks = []
        limit = self.max_chunk_size
        start = 0

        while(start < len(content)):

            text = content[start: limit]

            if "\n\n" in text:
                last = text.rfind("\n\n") + 2
            elif "\n" in text:
                last = text.rfind("\n") + 1
            elif "." in text:
                last = text.rfind(".") + 1
            elif "," in text:
                last = text.rfind(",") + 1
            elif " " in text:
                last = text.rfind(" ") + 1
            else:
                last = len(text)

            chunk = Chunk(
                content = content[start: start+last] + " " + str(file_path),
                file_path = str(file_path),
                first_character_index = start,
                last_character_index = start + last
            )

            chunks.append(chunk)

            start += last
            limit = start + self.max_chunk_size
        
        return chunks


    def python_splitter(self, content: str, file_path: Path) -> List[Chunk]:
        
        chunks = []
        start = 0
        class_pos = 0
        def_pos = 0
        limit = self.max_chunk_size

        while(start < len(content)):
            text = content[start: limit]

            if "class" in text:
                class_pos = text.rfind("class")
            if "def" in text:
                def_pos = text.rfind("def")
            if (class_pos + def_pos) <= 0:
                last = len(text)
            else:
                last = max(class_pos, def_pos)

            chunk = Chunk(
                content = content[start: start + last] + " " + str(file_path),
                file_path = str(file_path),
                first_character_index = start,
                last_character_index = start + last
            )

            chunks.append(chunk)
            start += last
            limit = start + self.max_chunk_size

        return chunks


    def splitter(self, path: str) -> List[List[Chunk]]:
        chunks = []

        vllm = Path(path)

        for file_path in tqdm(vllm.rglob("*")):
            if file_path.suffix in [".txt", ".md"]:
                content = file_path.read_text()
                chunks += self.text_splitter(
                    content,
                    file_path
                    )
            if file_path.suffix == ".py":
                content = file_path.read_text()
                chunks += self.python_splitter(
                    content,
                    file_path
                    )

        return chunks
