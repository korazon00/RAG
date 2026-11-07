from typing import List, Dict
from chunker import Chunk
import math
import time
import re
from tqdm import tqdm


class BM25():
    def __init__(self, query: str, chunks: List[Chunk]):
        self.chunks  = chunks
        self.query = query
        self.N = len(chunks)
        self.K1 = 1.2
        self.b = 0.75
        self.index = {}

        self.chunks_words = self.chunk_tokenizer()
        self.df = self.document_frequency(self.chunks_words)
        self.avgdl = self.average_document_length()


    def tokenizer(self, text):
        pattern = r'[a-zA-Z0-9]+'
        return re.findall(string=text, pattern=pattern)

    def chunk_tokenizer(self) -> List[List[str]]:
        res = []
        i = 0
        for chunk in self.chunks:
            res.append(self.tokenizer(chunk.content))
            print(i)
            i += 1
        return res

    def document_frequency(self, chunks_words: List[List[str]]) -> Dict[str, int]:
        
        words_dict = {w: 0 for lst in chunks_words for w in lst}
        # for word in tqdm(words_dict):
        #     print(word)
        #     for lst in chunks_words:
        #         if word in lst:
        #             words_dict[word] += 1

        for lst in tqdm(chunks_words):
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


    def compute_score(self, document: List[str]):
        query_tokens = self.query.lower().split()
        query_words  = {w: 0 for w in query_tokens}

        word_score = 0

        for w in query_words:
            query_words[w] = document.count(w)

        for w in query_words:
            idf = self.idf(w)
            tf = self.tf_score(query_words[w], len(document))
            word_score += idf * tf
            
        return word_score

    def bm_25_score(self, top_k: int):

        chunks_scores = {}

        for index, document in enumerate(self.chunks_words):
            chunks_scores[index] = self.compute_score(document)

        sorted_scores = sorted(chunks_scores.items(), key=lambda x: x[1], reverse=True)

        best_chunks = [self.chunks[index] for index, score in sorted_scores]
        
        return best_chunks[:top_k]