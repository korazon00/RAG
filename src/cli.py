from data_models import MinimalSource, RagDataset, MinimalSearchResults, StudentSearchResults, MinimalAnswer, StudentSearchResultsAndAnswer
from pathlib import Path
from chunker import Chunk, Splitter
from indexer import BM25
from evaluate import calculate_recall
from generation import build_prompt, generate
from typing import List, Dict
from rich import print
from tqdm import tqdm
import json


class CLI:
    def __init__(
       self,
       index_path: str = "data/processed/index.json",
       dir_name: str = "data/processed",
       raw_path:str = "data/raw/vllm-0.10.1"
    ):
        self.index_path = index_path
        self.dir_name = dir_name
        self.raw_path = raw_path
        self.bm_25 = self.get_bm25()


    def get_bm25(self) -> BM25:
        with open(self.index_path, "r") as f:
            chunks_data = json.load(f)
        chunks = [Chunk(**ch) for ch in chunks_data]
        bm25 = BM25(chunks)
        return bm25
        

    def index(self, max_chunk_size=2000):
        Path(self.dir_name).mkdir(parents=True, exist_ok=True)
        splitter = Splitter(max_chunk_size)
        chunks = splitter.splitter(self.raw_path)
        with open(self.index_path, "w") as f:
            json.dump([chunk.__dict__ for chunk in chunks], f, indent=2)
        self.bm_25 = self.get_bm25


    def search(self, query, k):

        best_chunks = self.bm_25.bm_25_score(query, k)
        return (best_chunks)


    def search_dataset(self, dataset_path, k, save_directory):

        dir = Path(save_directory)
        dir.mkdir(parents=True, exist_ok=True)
        output_file = dir / "search.json"

        with open(dataset_path, "r") as f:
            questions = json.load(f)

        dataset = RagDataset.model_validate(questions)

        search_results = []

        for q in tqdm(dataset.rag_questions):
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

        with open(output_file, "w") as f:
            f.write(student_results.model_dump_json(indent=4))

            
    def answer(self, query, k):
        best_chunks = self.search(query, k)
        prompt = build_prompt(best_chunks, query)
        answer = generate(prompt)
        return answer


    def answer_dataset(self, student_search_results_path, save_directory):

        dir = Path(save_directory)
        dir.mkdir(parents=True, exist_ok=True)
        output_file = dir / "answer_file"

        with open(student_search_results_path, "r") as f:
            search_results = json.load(f)

        results = search_results["search_results"]
        k = search_results["k"]
        answers = []
        for res in tqdm(results):
            answer = MinimalAnswer(
                **res,
                answer=self.answer(res["question"], k))
            answers.append(answer)

        res_and_ans = StudentSearchResultsAndAnswer(
            search_results = answers,
            k=k
        )

        with open(output_file, "w") as f:
            f.write(res_and_ans.model_dump_json(indent=4))


    def evaluate(self, student_search_results_path, dataset_path):

        with open(student_search_results_path, "r") as f:
            search_results = json.load(f)

        with open(dataset_path, "r") as f:
             ground_truth = json.load(f)

        recall = calculate_recall(
            ground_truth["rag_questions"],
            search_results["search_results"]
            )

        print(recall)