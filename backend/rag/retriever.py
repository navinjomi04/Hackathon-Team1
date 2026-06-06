from __future__ import annotations

from backend.rag.vector_store import search_chunks


def retrieve_context(query: str, doc_name: str | None = None) -> list[str]:
    """Retrieve relevant chunks for a given query."""
    return search_chunks(query, doc_name=doc_name)
