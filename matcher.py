from fuzzywuzzy import fuzz

def match_entities(entities, checklist):
    matched = {}
    missing = {}
    total_score = 0
    total_items = 0
    for category, required_list in checklist.items():
        matched[category] = []
        missing[category] = []
        entity_texts = [extraction.extraction_text for extraction in entities]

        for item in required_list:
            if any(fuzz.partial_ratio(item.lower(), ent.lower()) > 80 for ent in entity_texts):
                matched[category].append(item)
                total_score += 1
            else:
                missing[category].append(item)
            total_items += 1

    score = int((total_score/total_items) * 100) if total_items else 0
    return {
        "score" : score,
        "matched" : matched,
        "missing" : missing,
        "suggestion" : [f"consider adding: {item}" for cat in missing for item in missing[cat]]
    }