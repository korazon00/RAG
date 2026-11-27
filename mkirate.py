from pathlib import Path

dir_name = Path("mk/mk1")
dataset_path = Path("data/datasets/UnansweredQuestions/dataset_docs_public.json")
dir_name.mkdir(parents=True, exist_ok=True)

save_path = dir_name / dataset_path.name

print(save_path)
with open(save_path, 'w') as file:
    file.write("tchak")

