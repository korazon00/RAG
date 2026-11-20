from pathlib import Path
from chunker import Chunk, Splitter
from indexer import BM25
from data_models import MinimalSource, UnansweredQuestion, RagDataset, MinimalSearchResults, StudentSearchResults
from rich import print
import json


query = "how to configure the OpenAI ?"

search_results = []
top_k = 5

splitter = Splitter(max_chunk_size=2000)
chunks = splitter.splitter("data/raw/vllm-0.10.1")

bm_25 = BM25(chunks)

questions_file = "data/datasets_public/private/UnansweredQuestions/dataset_code_private.json"

with open(questions_file, "r") as file:
    questions = json.load(file)

unanswered_question = [
    UnansweredQuestion.model_validate(question) for question in questions["rag_questions"]
    ]

rag_dataset = RagDataset(rag_questions = unanswered_question)

search_results = []

for question in rag_dataset.rag_questions:

    best_chunks = bm_25.bm_25_score(question.question, top_k)
    retrieved_sources = [MinimalSource.model_validate(chunk) for chunk in best_chunks]

    result = MinimalSearchResults(
        question_id = question.question_id,
        question = question.question,
        retrieved_sources = [source.model_dump() for source in retrieved_sources]
    )
    search_results.append(result)

student_result = StudentSearchResults(
    search_results = search_results,
    k = top_k
    )

with open("output.json", "w") as f:
    f.write(student_result.model_dump_json(indent=4))




# best_chunks = bm_25.bm_25_score(query, 5)
# retrieved_sources = [MinimalSource.model_validate(chunk) for chunk in best_chunks]

# for chunk in retrieved_sources:
#     print((chunk))
#     print("#######" * 10)



# for chunk in chunks:
#     print(chunk.content)
#     print(f"size === {len(chunk.content)}")
#     print("#" * 20)
