from __future__ import annotations

from backend.intelligence.keyword_extractor import extract_keywords


def build_graph(text: str) -> dict[str, list]:
    if not text:
        return {"nodes": [], "edges": []}

    keywords = extract_keywords(text)[:6]
    nodes = [{"id": keyword, "label": keyword} for keyword in keywords]
    edges = []
    for index in range(len(keywords) - 1):
        edges.append({"source": keywords[index], "target": keywords[index + 1]})
    return {"nodes": nodes, "edges": edges}
