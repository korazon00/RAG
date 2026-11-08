from pathlib import Path
from chunker import Chunk, Splitter
from indexer import BM25
import json



query = "how to configure the OpenAI ?"

splitter = Splitter(max_chunk_size=2000)
chunks = splitter.splitter("vllm-0.10.1")

bm_25 = BM25(chunks)

questions_file = "data/datasets_public/public/UnansweredQuestions/dataset_docs_public.json"

with open(questions_file, "r") as file:
    d = json.load(file)

 for q in d["rag_questions"]:
    

best_chunks = bm_25.bm_25_score(query, 5)
for chunk in best_chunks:
    print(chunk.content)
    print("#######" * 10)



# for chunk in chunks:
#     print(chunk.content)
#     print(f"size === {len(chunk.content)}")
#     print("#" * 20)
