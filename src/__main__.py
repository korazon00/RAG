from pathlib import Path
from chunker import Chunk


def spliter(content, file_path, separators=None, max_chunk_size=200, start=0, end=None) -> list:

    if max_chunk_size <= 0:
        raise ValueError("max_chunk_size must be positive")

    if not end:
        end = len(content)

    if not separators:
        separators = ["\n\n", "\n", ".", ",", " "]
    
    if end - start <= max_chunk_size:
        return [Chunk(
            content = content,
            file_path = str(file_path),
            start = start,
            end = end
        )]
    
    end = max_chunk_size

    for separator in separators:
        end_pos = content.rfind(separator)
        if end_pos == -1 or start - end_pos > max_chunk_size:
            ...


    












vllm = Path("vllm-0.10.1")

for file_path in vllm.rglob("*"):
    if file_path.suffix in [".txt", ".md"]:
        content = file_path.read_text()
        spliter(
            content: str,
            file_path: Path
            )
        break
