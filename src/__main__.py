from pathlib import Path
from .chunker import Chunk


def splitter(content, file_path, separators=None, max_chunk_size=200, start=0, end=None) -> list:

    if max_chunk_size <= 0:
        raise ValueError("max_chunk_size must be positive")

    if end is None:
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

    limit = start + max_chunk_size
    text = content[start:limit]
    stop_here = None

    for separator in separators:
        position = text.rfind(separator)
        if position != -1:
            stop_here = start + position + len(separator)
            break

    if stop_here is None:
        stop_here = limit

    chunk = Chunk(
        content = content,
        file_path = str(file_path),
        start = start,
        end = stop_here
    )

    return [chunk] + splitter(
        content, file_path, separators, max_chunk_size, stop_here, end
    )





chunks = []

vllm = Path("vllm-0.10.1")

for file_path in vllm.rglob("*"):
    if file_path.suffix in [".txt", ".md"]:
        content = file_path.read_text()
        chunks += splitter(
            content,
            file_path
            )

for chunk in chunks:
    print(chunk.content[chunk.start:chunk.end])