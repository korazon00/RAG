from typing import List, Dict
from chunker import Chunk
import math


class BM25():
    def __init__(self, query: str, chunks: List[Chunk]):
        self.chunks  = chunks
        self.query = query
        self.N = len(chunks)
        self.K = 1.2
        self.b = 0.75


    def chunk_tokenizer(self) -> List[List[str]]:
        res = []
        for chunk in self.chunks:
            res.append(chunk.content.lower().split())
            print(res)

        return res

    def document_frequency(self, chunks_words: List[List[str]]) -> Dict[str, int]:
        
        words_dict = {w: 0 for lst in chunks_words for w in lst}

        for word in words_dict:
            for lst in chunks_words:
                if word in lst:
                    words_dict[word] += 1

        return words_dict


    def idf(self, word: str):
        chunks_words = self.chunk_tokenizer()
        df = self.document_frequency(chunks_words)
        if word not in df:
            return 0.0
        idf = math.log((self.N - df[word] + 0.5) / (df[word] +0.5) + 1)
        return idf


    def average_document_length(self):
        return (sum(len(chunk.content.split()) for chunk in self.chunks) / self.N)


    def tf_score(self, tf, doc_length):
        avgdl = self.average_document_length()
  
        tf_score = (
            tf * (self.K +  1)
            ) / (
                tf + self.K * (1 - self.b + (self.b * (doc_length / avgdl))))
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

    def bm_25_score(self):
        chunks = self.chunk_tokenizer()
        chunks_scores = {}

        for index, document in enumerate(chunks):
            chunks_scores[index] = self.compute_score(document)

        return chunks_scores

            



ggg = BM25("ihin", [])
print(ggg.document_frequency([["kkkkkkk", "jjjjjjj"], ["ytrew", "jjjjjjj"]]))
print(ggg.idf("jjjjjjj"))