from data_models import MinimalSource, UnansweredQuestion, MinimalSearchResults, StudentSearchResults, MinimalAnswer, StudentSearchResultsAndAnswer
from pathlib import Path
from chunker import Chunk, Splitter
from indexer import BM25
from generation import build_prompt, generate
from typing import List, Dict
from rich import print
import json




class CLI():

    def index(self, max_chunk_size=2000):
        Path("data/processed").mkdir(parents=True, exist_ok=True)
        splitter = Splitter(max_chunk_size)
        chunks = splitter.splitter("data/raw/vllm-0.10.1")
        with open("data/processed/index.json", "w") as f:
            json.dump([chunk.__dict__ for chunk in chunks], f, indent=2)


    def search(self, query, k):
        with open("data/processed/index.json", "r") as f:
            chunks_data = json.load(f)
            chunks = [Chunk(**c) for c in chunks_data]

        bm_25 = BM25(chunks)
        best_chunks = bm_25.bm_25_score(query, k)
        return (best_chunks)


    def search_dataset(self, dataset_path, k, save_directory):

        with open(dataset_path, "r") as f:
            questions = json.load(f)

        unanswered_questions = [
            UnansweredQuestion.model_validate(q) for q in questions["rag_questions"]
        ]

        search_results = []

        for q in unanswered_questions:
            best_chunks = self.search(q.question, k)
            retrieved_sources = [
                MinimalSource.model_validate(ch) for ch in best_chunks
            ]

            res = MinimalSearchResults(
                question_id = q.question_id,
                question = q.question,
                retrieved_sources = retrieved_sources
            )

            search_results.append(res)

        student_results = StudentSearchResults(
            search_results = search_results,
            k = k
        )

        with open(save_directory, "w") as f:
            f.write(student_results.model_dump_json(indent=4))

            

    def answer(self, query, k):
        best_chunks = self.search(query, k)
        prompt = build_prompt(best_chunks, query)
        answer = generate(prompt)
        return answer


    def answer_dataset(self, student_search_results_path, save_directory):
        with open(student_search_results_path, "r") as f:
            search_results = json.load(f)

        results = search_results["search_results"]
        k = search_results["k"]
        answers = []
        for res in results:
            answer = MinimalAnswer(
                **res,
                answer=self.answer(res.question, k))
            answers.append(answer)

        res_and_ans = StudentSearchResultsAndAnswer(
            search_results = answers,
            k=k
        )

        with open(save_directory, "w") as f:
            f.write(res_and_ans.model_dump_json(indent=4))

    def evaluate(self, student_search_results_path, dataset_path):
        ...