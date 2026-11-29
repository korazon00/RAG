from src.data_models import MinimalSource

def sources_to_set(sources:list[MinimalSource]) -> list[set]:
    return [
        set((
            source.file_path,
            source.first_character_index,
            source.last_character_index
        )) for source in sources
    ]


def calculate_recall(ground_truth: list[set], retreved: list[set]) -> int:
    