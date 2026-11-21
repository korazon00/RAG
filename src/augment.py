
from transformers import AutoTokenizer, AutoConfig   
from chunker import Chunk
from typing import List



model_name = "Qwen/Qwen3-0.6B"

tokenizer = AutoTokenizer.from_pretrained(model_name)
config = AutoConfig.from_pretrained(model_name)

max_context = config.max_position_embeddings
reserved = 512


def build_prompt(chunks: List[Chunk], query: str) -> str:

    max_token = max_context - reserved

    total_tokens = len(tokenizer.encode(query))

    selected = []

    for chunk in chunks:
        chunk_tokens = len(tokenizer.encode(chunk.content))
        if total_tokens + chunk_tokens > max_token:
            continue
        selected.append(chunk.content)
        total_tokens += chunk_tokens

    context = "\n\n".join(selected)
    prompt = f"Use the following context to answer the question.\n\nContext:\n{context}\n\nQuestion: {query}"

    return prompt