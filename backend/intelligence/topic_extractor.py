from __future__ import annotations


def extract_topics(text: str) -> list[str]:
    if not text:
        return []

    words = [word.strip(".,;:\"'()[]") for word in text.split()]
    candidates = [word for word in words if word.istitle() and len(word) > 3]
    unique = []
    for word in candidates:
        if word not in unique:
            unique.append(word)
        if len(unique) >= 5:
            break
    return unique
