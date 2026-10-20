from pathlib import Path
from chunker import Chunk


def spliter(content, file_path, max_chunk_size=200, start=0, end=None):
    if max_chunk_size <= 0:
        raise ValueError("max_chunk_size most be positive number")


vllm = Path("vllm-0.10.1")

for file_path in vllm.rglob("*"):
    if file_path.suffix in [".txt", ".md"]:
        content = file_path.read_text()
        spliter(
            content: str,
            file_path: Path
            )
        break
