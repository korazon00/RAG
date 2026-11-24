from pathlib import Path
from chunker import Chunk, Splitter
from indexer import BM25
from rich import print




class CLI():

    def index(self, max_chunk_size=2000):
        splitter = Splitter(max_chunk_size)
        chunks = splitter.splitter("data/raw/vllm-0.10.1")
        with open("data/processed/index.txt")


    def search(self, query, k):
        print(f"query: {query}, k: {k}")


    def search_dataset(self, dataset_path, k, save_directory):
        ...


    def answer(self, query, k):
        ...


    def answer_dataset(self, student_search_results_path, save_directory):
        ...


    def evaluate(self, student_search_results_path, dataset_path):
        ...