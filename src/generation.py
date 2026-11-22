
from transformers import AutoTokenizer, AutoConfig, AutoModelForCausalLM, pipeline
from chunker import Chunk
from typing import List


model_name = "Qwen/Qwen3-0.6B"

model = AutoModelForCausalLM.from_pretrained(model_name)
tokenizer = AutoTokenizer.from_pretrained(model_name)
config = AutoConfig.from_pretrained(model_name)

max_context = config.max_position_embeddings
reserved = 512

pipe = pipeline(
    task="text-generation",
    model=model_name,
    return_full_text=False)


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
    # prompt = f"Use the following context to answer the question.\n\nContext:\n{context}\n\nQuestion: {query}"

    # return prompt
    messages = [
        {"role": "system", "content": "You are a helpful assistant. Answer the question using only the provided context."},
        {"role": "user", "content": f"Context:\n{context}\n\nQuestion: {query}"},
    ]

    # return tokenizer.apply_chat_template(messages, tokenize=False, enable_thinking=False)

    return tokenizer.apply_chat_template(
    messages,
    tokenize=False,
    add_generation_prompt=True,
    enable_thinking=False  # ← this removes the  block
)   

def generate(prompt: str) -> str:
    output = pipe(prompt, max_new_tokens=reserved)
    return output[0]["generated_text"]