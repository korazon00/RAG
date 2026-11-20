
from transformers import AutoTokenizer
# from chunker import Chunk

def build_prompt() -> str:
    model_name = "Qwen/Qwen3-0.6B"

    tokenizer = AutoTokenizer.from_pretrained(model_name)

    text = "how to configure the OpenAI ?"

    tokens = tokenizer.encode(text)

    for t in tokens:
        print(tokenizer.decode(t))

    print((tokens))

build_prompt()