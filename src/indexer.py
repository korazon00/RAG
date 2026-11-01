from typing import List, Dict
from chunker import Chunk



class BM25():
    def __init__(self,query: str, chunks: List[Chunk]):
        self.chunks  = chunks
        self.query = query
        self.N = len(chunks)
        self.query_tokens = query.lower().split()


    def chunk_tokenizer(self) -> List[str]:
        res = []
        for chunk in self.chunks:
            res.append(chunk.content.lower().split())

        return res

    def document_frequency(self, chunks_words: List[List[str]]) -> Dict[str, int]:
        
        words_dict = {w: 0 for lst in chunks_words for w in lst}

        for word in words_dict:
            for lst in chunks_words:
                if word in lst:
                    words_dict[word] += 1

        return words_dict


    def idf(self, word: str):







ggg = BM25("ihin", [])
print(ggg.document_frequency([["kkkkkkk", "jjjjjjj"], ["ytrew", "jjjjjjj"]]))