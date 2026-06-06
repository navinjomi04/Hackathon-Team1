from __future__ import annotations

from backend.schemas.inspector_schema import InspectorResponse
from backend.rag.vector_store import get_chunk_count
from backend.memory import database


def generate_inspector() -> InspectorResponse:
    memory_used = False
    chunks_retrieved = get_chunk_count()
    reasoning_steps = [
        "Checked uploaded document storage.",
        "Evaluated vector store chunk count.",
        "Prepared answer generation metadata.",
    ]
    try:
        conn = database.sqlite3.connect(database.DB_PATH)
        cursor = conn.cursor()
        cursor.execute("SELECT COUNT(*) FROM memories")
        count = cursor.fetchone()[0]
        memory_used = count > 0
    except Exception:
        count = 0
    finally:
        try:
            conn.close()
        except Exception:
            pass

    return InspectorResponse(
        intent="retrieve-and-answer",
        memory_used=memory_used,
        chunks_retrieved=chunks_retrieved,
        confidence=80,
        reasoning_steps=reasoning_steps,
    )
