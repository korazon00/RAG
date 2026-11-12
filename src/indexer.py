from typing import List, Dict
from chunker import Chunk
from pathlib import Path
import math
import time
import re
from tqdm import tqdm


class BM25():
    def __init__(self,chunks: List[Chunk]):
        self.chunks  = chunks
        self.N = len(chunks)
        self.K1 = 1.2
        self.b = 0.75
        self.index = {}

        self.chunks_words = self.chunk_tokenizer()
        self.df = self.document_frequency(self.chunks_words)
        self.avgdl = self.average_document_length()


    # def tokenizer(self, text: str, path: str) -> list[str]:
    #     text_pattern = re.compile(
    #         r"[^\W_]+(?:[_'-][^\W_]+)*")
    #     py_pattern = re.compile(r'[a-zA-Z0-9_{}-]+')
    #     suffix = Path(path).suffix
    #     if suffix in {".md", ".txt"}:
    #         return text_pattern.findall(text.lower())
    #     elif suffix == ".py" :
    #         return py_pattern.findall(text.lower())
    #     else:
    #         return []
        
    def tokenizer(self, text: str, path: str) -> list[str]:
        suffix = Path(path).suffix.lower()

        patterns = {
            ".md": r"[^\W_]+(?:[_'-][^\W_]+)*",
            ".txt": r"[^\W_]+(?:[_'-][^\W_]+)*",
            ".py": r'[a-zA-Z0-9_{}-]+'
        }

        pattern = patterns.get(suffix)

        if pattern is None:
            return []

        return re.findall(pattern, text.lower())

    # def tokenizer(self, text):
    #     pattern = r'[a-zA-Z0-9_{}-]+'
    #     return re.findall(string=text, pattern=pattern)

    def chunk_tokenizer(self) -> List[List[str]]:
        # res = []

        # for chunk in self.chunks:
        #     res.append(self.tokenizer(chunk.content.lower()), path=chunk.file_path)
        # return res
        return [
            self.tokenizer(chunk.content, chunk.file_path)
            for chunk in self.chunks
        ]

    def document_frequency(self, chunks_words: List[List[str]]) -> Dict[str, int]:
        
        words_dict = {w: 0 for lst in chunks_words for w in lst}
        # for word in tqdm(words_dict):
        #     print(word)
        #     for lst in chunks_words:
        #         if word in lst:
        #             words_dict[word] += 1

        for lst in chunks_words:
            for word in set(lst):
                words_dict[word] = words_dict.get(word, 0) + 1 
              
        return words_dict


    def idf(self, word: str):

        if word not in self.df:
            return 0.0
        idf = math.log((self.N - self.df[word] + 0.5) / (self.df[word] +0.5) + 1)
        return idf


    def average_document_length(self):
        return (sum(len(chunk.content.split()) for chunk in self.chunks) / self.N)


    def tf_score(self, tf, doc_length):
  
        tf_score = (
            tf * (self.K1 +  1)
            ) / (
                tf + self.K1 * (1 - self.b + (self.b * (doc_length / self.avgdl))))
        return tf_score


    def querytokenizer(self, query: str) -> list[str]:
        pattern = r"[^\W]+(?:['-][^\W]+)*"
        return re.findall(pattern, query.lower())

    def compute_score(self, query: str,document: List[str]):
        query_tokens = self.querytokenizer(query)
        query_words  = {w: 0 for w in query_tokens}

        word_score = 0

        for w in query_words:
            query_words[w] = document.count(w)

        for w in query_words:
            idf = self.idf(w)
            tf = self.tf_score(query_words[w], len(document))
            word_score += idf * tf
            
        return word_score

    def bm_25_score(self, query: str, top_k: int):

        chunks_scores = {}

        for index, document in enumerate(self.chunks_words):
            chunks_scores[index] = self.compute_score(query, document)

        sorted_scores = sorted(chunks_scores.items(), key=lambda x: x[1], reverse=True)

        best_chunks = [self.chunks[index] for index, score in sorted_scores]
        
        return best_chunks[:top_k]