from pathlib import Path
from chunker import Chunk, Splitter
from indexer import BM25

import os


# c = 0
# for root, folers, files in os.walk("/home/faeljedd/Desktop/RAG/vllm-0.10.1"):
#     for file in files:
#         ext = os.path.splitext(file)[1]

#         if ext in ".py":
#             full_path = os.path.join(root, file)
#             print(full_path)
#             c += 1

#         if ext in ".md" or ext in ".txt":
#             full_path = os.path.join(root, file)
#             print(full_path)
#             c += 1

# print(c)




query = "how to configure the OpenAI ?"

splitter = Splitter(max_chunk_size=2000)
chunks = splitter.splitter("vllm-0.10.1")

bm_25 = BM25(query, chunks)
print("^^^^^^^^6")
best_chunks = bm_25.bm_25_score(5)
for chunk in best_chunks:
    print(chunk.content)
    print("#######" * 10)

# for chunk in chunks:
#     print(chunk.content)
#     print(f"size === {len(chunk.content)}")
#     print("#" * 20)
