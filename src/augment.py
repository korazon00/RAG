
from transformers import Autotokonizer, Autoconfig
from chunker import Chunk

def build_prompt() -> str:
    model_name = "Qwen/Qwen3-0.6B"

    tokenizer = Autotokonizer.from_pretrained(model_name)
    config = Autoconfig.from_pretrained(model_name)

    max_context = config.max_position_embeddings
    reserved = 512

    text = "how to configure the OpenAI ?"

    tokens = tokenizer.encode(text)

    print(len(tokens))

build_prompt()