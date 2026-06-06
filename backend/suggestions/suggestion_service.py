from __future__ import annotations


def generate_suggestions(context: str) -> list[str]:
    if not context:
        return [
            "Upload a document to get started.",
            "Ask a question about your uploaded document.",
            "Remember to include the document name in your query.",
        ]

    return [
        "What are the main takeaways from the uploaded document?",
        "Which sections of the document are most important?",
        "What background information is missing from the document?",
        "Can you compare the document themes to existing knowledge?",
    ]
