import re
from difflib import SequenceMatcher
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


def split_sentences(text):
    cleaned = re.sub(r"\s+", " ", text).strip()
    if not cleaned:
        return []
    return [s.strip() for s in re.split(r"(?<=[.!?])\s+", cleaned) if s.strip()]


def get_tfidf_score(source_text, target_text):
    if not source_text.strip() or not target_text.strip():
        return 0.0

    try:
        vectorizer = TfidfVectorizer(stop_words="english")
        matrix = vectorizer.fit_transform([source_text, target_text])
        score = cosine_similarity(matrix[0:1], matrix[1:2])[0][0]
        return round(float(score) * 100, 2)
    except ValueError:
        return 0.0


def find_matching_sentences(source_text, target_text, threshold=0.65):
    source_sentences = split_sentences(source_text)
    target_sentences = split_sentences(target_text)
    matches = []

    for target in target_sentences:
        best_ratio = 0.0
        best_source = ""

        for source in source_sentences:
            ratio = SequenceMatcher(None, source.lower(), target.lower()).ratio()
            if ratio > best_ratio:
                best_ratio = ratio
                best_source = source

        if best_ratio >= threshold:
            severity = "High" if best_ratio >= 0.85 else "Medium"
            matches.append({
                "target": target,
                "source": best_source,
                "score": round(best_ratio * 100, 2),
                "severity": severity,
            })

    return matches


def analyze_documents(source_text, target_text, threshold=0.65):
    tfidf_score = get_tfidf_score(source_text, target_text)
    matches = find_matching_sentences(source_text, target_text, threshold)
    total_sentences = len(split_sentences(target_text))

    sentence_coverage = 0.0
    if total_sentences > 0:
        sentence_coverage = round((len(matches) / total_sentences) * 100, 2)

    overall_score = round((tfidf_score * 0.6) + (sentence_coverage * 0.4), 2)

    return {
        "overall_score": overall_score,
        "tfidf_score": tfidf_score,
        "sentence_coverage": sentence_coverage,
        "total_sentences": total_sentences,
        "matched_count": len(matches),
        "matches": matches,
    }