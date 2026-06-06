from __future__ import annotations
from backend.rag.embeddings import update_vocabulary, generate_embeddings, _get_vector
from backend.utils.constants import TOP_K

# Enhanced vector store with TF-IDF based retrieval
_VECTOR_STORE: dict[str, list] = {
    "chunks": [],
    "embeddings": [],
    "metadata": [], 
}

def _cosine_similarity(vec_a: list[float], vec_b: list[float]) -> float:
    if len(vec_a) != len(vec_b):
        # Handle cases where vocab size changed
        min_len = min(len(vec_a), len(vec_b))
        vec_a = vec_a[:min_len]
        vec_b = vec_b[:min_len]
        
    numerator = sum(a * b for a, b in zip(vec_a, vec_b))
    sum_a = sum(a * a for a in vec_a) ** 0.5
    sum_b = sum(b * b for b in vec_b) ** 0.5
    if sum_a == 0 or sum_b == 0:
        return 0.0
    return numerator / (sum_a * sum_b)

def store_chunks(chunks: list[str], doc_name: str = "default") -> None:
    # Append new chunks
    _VECTOR_STORE["chunks"].extend(chunks)
    _VECTOR_STORE["metadata"].extend([{"doc_name": doc_name}] * len(chunks))
    
    # Re-calculate ALL embeddings with updated global vocabulary
    # This ensures consistency for keyword matching across all docs.
    update_vocabulary(_VECTOR_STORE["chunks"])
    _VECTOR_STORE["embeddings"] = generate_embeddings(_VECTOR_STORE["chunks"])

def search_chunks(query: str, k: int = TOP_K, doc_name: str | None = None) -> list[str]:
    if not _VECTOR_STORE["chunks"]:
        return []

    query_embedding = _get_vector(query)
    
    indices = range(len(_VECTOR_STORE["chunks"]))
    if doc_name:
        indices = [i for i in indices if _VECTOR_STORE["metadata"][i]["doc_name"] == doc_name]

    if not indices:
        return []

    # Calculate scores with a strong preference for keyword overlap
    scores = []
    for idx in indices:
        sim = _cosine_similarity(query_embedding, _VECTOR_STORE["embeddings"][idx])
        # Multi-stage filtering: strictly relevant keywords
        scores.append((sim, idx))
        
    scores.sort(key=lambda item: item[0], reverse=True)
    
    # Thresholding: If the top match is very weak, return nothing to prevent hallucinations
    if scores and scores[0][0] < 0.05:
        return []
        
    top_indices = [idx for sim, idx in scores[:k] if sim > 0.01]
    return [_VECTOR_STORE["chunks"][idx] for idx in top_indices]

def get_chunk_count(doc_name: str | None = None) -> int:
    if doc_name:
        return len([m for m in _VECTOR_STORE["metadata"] if m["doc_name"] == doc_name])
    return len(_VECTOR_STORE["chunks"])

def clear_document_chunks(doc_name: str) -> None:
    indices_to_keep = [i for i, m in enumerate(_VECTOR_STORE["metadata"]) if m["doc_name"] != doc_name]
    _VECTOR_STORE["chunks"] = [_VECTOR_STORE["chunks"][i] for i in indices_to_keep]
    _VECTOR_STORE["embeddings"] = [_VECTOR_STORE["embeddings"][i] for i in indices_to_keep]
    _VECTOR_STORE["metadata"] = [_VECTOR_STORE["metadata"][i] for i in indices_to_keep]
    if _VECTOR_STORE["chunks"]:
        update_vocabulary(_VECTOR_STORE["chunks"])
        _VECTOR_STORE["embeddings"] = generate_embeddings(_VECTOR_STORE["chunks"])
