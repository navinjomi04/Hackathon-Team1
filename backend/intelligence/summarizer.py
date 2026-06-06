from __future__ import annotations


def summarize_document(text: str) -> str:
    if not text:
        return ""
    sentences = [sentence.strip() for sentence in text.replace("\n", " ").split(".") if sentence.strip()]
    return " ".join(sentences[:3]) + ("." if sentences else "")
