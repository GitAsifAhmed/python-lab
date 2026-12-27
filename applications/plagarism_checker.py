import re
from difflib import SequenceMatcher


def split_sentences(text):
    return [s.strip() for s in re.split(r"(?<=[.!?])\s+", text) if s.strip()]


def find_matching_sentences(source_text, target_text, threshold=0.75):
    source_sentences = split_sentences(source_text)
    target_sentences = split_sentences(target_text)
    matches = []

    for target in target_sentences:
        for source in source_sentences:
            ratio = SequenceMatcher(None, source.lower(), target.lower()).ratio()
            if ratio >= threshold:
                matches.append({
                    "target": target,
                    "source": source,
                    "score": round(ratio * 100, 2)
                })
                break

    return matches


if __name__ == "__main__":
    original = "Machine learning enables systems to learn from data. It is widely used in healthcare."
    submission = "Machine learning allows systems to learn from data. Cooking is a fun hobby."

    results = find_matching_sentences(original, submission)
    for match in results:
        print(f"Match ({match['score']}%): {match['target']}")