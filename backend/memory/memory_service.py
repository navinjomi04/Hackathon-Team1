from __future__ import annotations

from backend.memory import database


def remember_fact(key: str, value: str) -> None:
    database.save_memory(key, value)


def retrieve_memory(query: str) -> list[dict[str, str]]:
    conn = database.sqlite3.connect(database.DB_PATH)
    try:
        cursor = conn.cursor()
        pattern = f"%{query}%"
        cursor.execute(
            "SELECT key, value FROM memories WHERE key LIKE ? OR value LIKE ? ORDER BY created_at DESC",
            (pattern, pattern),
        )
        return [{"key": row[0], "value": row[1]} for row in cursor.fetchall()]
    finally:
        conn.close()


def get_timeline() -> list[dict[str, str]]:
    conn = database.sqlite3.connect(database.DB_PATH)
    try:
        cursor = conn.cursor()
        cursor.execute(
            "SELECT created_at, question, answer FROM conversations ORDER BY created_at DESC LIMIT 20"
        )
        return [
            {"timestamp": row[0], "event": f"Q: {row[1]} A: {row[2]}"}
            for row in cursor.fetchall()
        ]
    finally:
        conn.close()
