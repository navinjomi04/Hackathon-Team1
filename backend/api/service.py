from __future__ import annotations

import os
import tempfile
from typing import Any

from backend.intelligence.graph_builder import build_graph
from backend.intelligence.keyword_extractor import extract_keywords
from backend.intelligence.summarizer import summarize_document
from backend.intelligence.topic_extractor import extract_topics
from backend.inspector.inspector_service import generate_inspector
from backend.llm.groq_client import generate_answer
from backend.memory.database import initialize_database, save_document, save_conversation
from backend.memory.memory_service import get_timeline
from backend.rag.chunker import create_chunks
from backend.rag.pdf_loader import load_pdf
from backend.rag.vector_store import store_chunks
from backend.rag.retriever import retrieve_context
from backend.suggestions.suggestion_service import generate_suggestions

initialize_database()

_uploaded_documents: list[dict[str, Any]] = []
_current_document_text: str = ""
_current_document_name: str = ""


def _load_text_from_file(file: Any) -> tuple[str, str]:
    if isinstance(file, str):
        document_name = os.path.basename(file)
        if file.lower().endswith(".pdf"):
            return load_pdf(file), document_name
        with open(file, "r", encoding="utf-8", errors="ignore") as handle:
            return handle.read(), document_name

    if hasattr(file, "read"):
        document_name = getattr(file, "name", "uploaded_document")
        content = file.read()
        if isinstance(content, bytes):
            if document_name.lower().endswith(".pdf"):
                with tempfile.NamedTemporaryFile(delete=False, suffix=".pdf") as temp_file:
                    temp_file.write(content)
                    temp_path = temp_file.name
                try:
                    text = load_pdf(temp_path)
                finally:
                    os.unlink(temp_path)
                return text, document_name
            text = content.decode("utf-8", errors="ignore")
            return text, document_name
        return str(content), document_name

    raise ValueError("Unsupported file type. Provide a file path or file-like object.")


def upload_document(file: Any) -> dict[str, Any]:
    global _current_document_text, _current_document_name

    document_text, document_name = _load_text_from_file(file)

    _current_document_text = document_text
    _current_document_name = document_name

    chunks = create_chunks(document_text)

    store_chunks(chunks, doc_name=document_name)

    save_document(document_name)

    document_info = {
        "name": document_name,
        "chunks": len(chunks),
        "summary": summarize_document(document_text),
    }

    _uploaded_documents.append(document_info)

    return document_info


def ask_question(question: str, doc_name: str | None = None) -> str:
    if not question:
        return "Please provide a question."

    context_chunks = retrieve_context(question, doc_name=doc_name)
    context = "\n\n".join(context_chunks)
    answer = generate_answer(question, context)
    save_conversation(question, answer)
    return answer


def get_document_summary() -> dict[str, Any]:
    if not _current_document_text:
        return {"summary": "No document uploaded.", "topics": [], "keywords": []}

    return {
        "summary": summarize_document(_current_document_text),
        "topics": extract_topics(_current_document_text),
        "keywords": extract_keywords(_current_document_text),
    }


def get_memory_timeline() -> list[dict[str, str]]:
    return get_timeline()


def get_knowledge_graph() -> dict[str, list]:
    return build_graph(_current_document_text)


def get_agent_inspector() -> dict[str, Any]:
    inspector = generate_inspector()
    return {
        "intent": inspector.intent,
        "memory_used": inspector.memory_used,
        "chunks_retrieved": inspector.chunks_retrieved,
        "confidence": inspector.confidence,
        "reasoning_steps": inspector.reasoning_steps,
    }


def get_related_questions() -> list[str]:
    return generate_suggestions(_current_document_text)


def get_uploaded_documents() -> list[dict[str, Any]]:
    return _uploaded_documents
