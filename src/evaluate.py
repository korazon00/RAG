from typing import Dict, List

def is_source_found(reference, retrieved) -> bool:
    if reference["file_path"] != retrieved["file_path"]:
        return False

    start1 = reference["first_character_index"]
    start2 = retrieved["first_character_index"]
    end1 = reference["last_character_index"]
    end2 = retrieved["last_character_index"]

    intersection = max(0, (min(end1, end2) - max(start1, start2)))
    union = max(end1, end2) - min(start1, start2)

    if union == 0:
        return False

    iou = intersection / union

    return iou >= 0.05


def calculate_recall(rag_questions: List[Dict], search_results: List[Dict]) -> int:
    found_sources = 0

    for question, results in zip(rag_questions, search_results):
        for source in results["retrieved_sources"]:
            if is_source_found(question["sources"][0], source):
                found_sources += 1
                break

    return found_sources / len(rag_questions)
