from typing import List, Dict
from chunker import Chunk
import math


class BM25():
    def __init__(self,query: str, chunks: List[Chunk]):
        self.chunks  = chunks
        self.query = query
        self.N = len(chunks)
        self.query_tokens = query.lower().split()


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






ggg = BM25("ihin", [])
print(ggg.document_frequency([["kkkkkkk", "jjjjjjj"], ["ytrew", "jjjjjjj"]]))
print(ggg.idf("jjjjjjj"))