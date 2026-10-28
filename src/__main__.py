from pathlib import Path
from .chunker import Chunk, Splitter


splitter = Splitter(max_chunk_size=200)
chunks = splitter.splitter("vllm-0.10.1")


for chunk in chunks:
    print(chunk.content)
    print(f"size === {len(chunk.content)}")
    print("#" * 20)