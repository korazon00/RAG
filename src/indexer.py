from typing import List
from chunker import Chunk



class BM25():
    def __init__(self,query: str, chunks: List[Chunk]):
        self.chunks  = chunks
        self.query = query
        self.query_tokens = query.lower().split()




    def chunk_tokenizer(self) -> List[str]:
        res = []
        for chunk in self.chunks:
            res.append(chunk.content.lower().split())

        return res