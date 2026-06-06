from __future__ import annotations


def create_chunks(text: str, chunk_size: int = 1000, chunk_overlap: int = 100) -> list[str]:
    """
    Split text into chunks of approximately chunk_size characters with overlap.
    """
    if not text:
        return []

    chunks = []
    start = 0
    text_len = len(text)

    while start < text_len:
        end = start + chunk_size
        chunks.append(text[start:end])
        if end >= text_len:
            break
        start += (chunk_size - chunk_overlap)

    return chunks
