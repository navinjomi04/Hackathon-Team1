from __future__ import annotations

STOPWORDS = {
    "the",
    "and",
    "for",
    "with",
    "that",
    "this",
    "from",
    "which",
    "are",
    "was",
    "were",
    "have",
    "has",
    "had",
}


def extract_keywords(text: str) -> list[str]:
    if not text:
        return []

    words = [word.strip(".,;:\"'()[]{}").lower() for word in text.split()]
    frequency: dict[str, int] = {}
    for word in words:
        if len(word) < 3 or word in STOPWORDS:
            continue
        frequency[word] = frequency.get(word, 0) + 1

    sorted_keywords = sorted(frequency.items(), key=lambda item: item[1], reverse=True)
    return [keyword for keyword, _ in sorted_keywords[:10]]
