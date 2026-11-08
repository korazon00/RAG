from pathlib import Path
from chunker import Chunk, Splitter
from indexer import BM25
import json


query = "how to configure the OpenAI ?"

search_results = []
top_k = 2

splitter = Splitter(max_chunk_size=2000)
chunks = splitter.splitter("vllm-0.10.1")

bm_25 = BM25(chunks)

questions_file = "data/datasets_public/public/UnansweredQuestions/dataset_docs_public.json"

with open(questions_file, "r") as file:
    d = json.load(file)

# print(d["rag_questions"][0])
# for question in d["rag_questions"]:
#     best_chunks = bm_25.bm_25_score(question[1], top_k)
#     for chunk in best_chunks:
#         retrieved_sources = {
#             "file_path": chunk.file_path,
#             "first_character_index": chunk.start,
#             "last_character_index": chunk.end
#     }

#         res = {"question_id": question[0],
#             "question": question[1],
#             "retrieved_sources":
#             }




    # search_results.append()
    

best_chunks = bm_25.bm_25_score(query, 5)
for chunk in best_chunks:
    print(type(chunk))
    print("#######" * 10)



# for chunk in chunks:
#     print(chunk.content)
#     print(f"size === {len(chunk.content)}")
#     print("#" * 20)
