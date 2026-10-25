from pathlib import Path
from .chunker import Chunk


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
    limit = max_chunk_size

    while(start < len(content)-1):
        text = content[start: limit]
        # print(text)
        if "class" in text:
            last = text.rfind("class")
        elif "def" in text:
            last = text.rfind("def")
        else:
            last = len(text) - 1

        chunk = Chunk(
            content = content[start: start + last],
            file_path = str(file_path),
            start = start,
            end = start + last
        )

        chunks.append(chunk)
        print(chunk.content)
        start += last
        limit = start + max_chunk_size
        # print(start, limit)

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