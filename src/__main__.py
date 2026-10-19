from pathlib import Path


vllm = Path("vllm-0.10.1")

py_content = []
text_content = []

for file_path in vllm.rglob("*"):
    if file_path.suffix in [".txt", ".md"]:
        
