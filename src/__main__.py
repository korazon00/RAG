from pathlib import Path
from .chunker import Chunk
import time


def text_splitter(content, file_path, max_chunk_size=200) -> list[Chunk]:

    chunks = []
    limit = max_chunk_size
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
            content = content[start: start+last],
            file_path = str(file_path),
            start = start,
            end = start + last
        )

        chunks.append(chunk)

        start += last
        limit = start + max_chunk_size
    
    return chunks




def python_splitter(content, file_path, max_chunk_size=200) -> list[Chunk]:
    
    chunks = []
    start = 0
    class_pos = 0
    def_pos = 0
    limit = max_chunk_size

    while(start < len(content)):
        text = content[start: limit]

        if "class" in text:
            class_pos = text.rfind("class ")
        if "def" in text:
            def_pos = text.rfind("def ")
        if (class_pos + def_pos) <= 0:
            last = len(text)
        else:
            last = max(class_pos, def_pos)

        # print(f"start:::: {start}" )
        # print(f"limit:::: {limit}" )
        # print(f"last:::: {last}" )
        # time.sleep(1)

        chunk = Chunk(
            content = content[start: start + last],
            file_path = str(file_path),
            start = start,
            end = start + last
        )

        chunks.append(chunk)
        start += last
        limit = start + max_chunk_size

    return chunks






chunks = []

vllm = Path("vllm-0.10.1")

for file_path in vllm.rglob("*"):
    # if file_path.suffix in [".txt", ".md"]:
    #     content = file_path.read_text()
    #     chunks += text_splitter(
    #         content,
    #         file_path
    #         )
    if file_path.suffix == ".py":
        content = file_path.read_text()
        chunks += python_splitter(
            content,
            file_path
            )

for chunk in chunks:
    print(chunk.content)
    print(f"size === {len(chunk.content)}")
    print("#" * 20)