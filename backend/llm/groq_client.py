from __future__ import annotations
import re

def generate_answer(question: str, context: str) -> str:
    """
    Synthesizes a natural language answer from the provided context.
    Returns a window of sentences around the best matches to ensure completeness.
    """
    if not question:
        return "Please ask a specific question."
    if not context or context.strip() == "":
        return "I could not find information about that in the uploaded documents."

    # Identify intent keywords
    q_words = [w for w in re.findall(r'\w+', question.lower()) if len(w) > 2]
    stop_words = {'what', 'is', 'are', 'the', 'how', 'do', 'i', 'of', 'in', 'and', 'to', 'for', 'with', 'about', 'any'}
    intent_words = [w for w in q_words if w not in stop_words]
    if not intent_words: intent_words = q_words

    # Split into sentences but keep track of indices
    sentences = re.split(r'(?<=[.!?])\s+|\n', context)
    sentences = [s.strip() for s in sentences if s.strip()]
    
    if not sentences:
        return "I found some documents, but they appear to be empty or unreadable."

    scored_indices = []
    for i, sentence in enumerate(sentences):
        s_words = set(re.findall(r'\w+', sentence.lower()))
        score = sum(1 for word in intent_words if word in s_words)
        if score > 0:
            scored_indices.append((score, i))
            
    if not scored_indices:
        return f"I found some documents, but none specifically address your query about: {question}"

    # Find the best match
    scored_indices.sort(key=lambda x: x[0], reverse=True)
    best_score, best_idx = scored_indices[0]
    
    # Capture a window around the best match (e.g., 1 before, 3 after)
    start = max(0, best_idx)
    end = min(len(sentences), best_idx + 4)
    
    result_sentences = sentences[start:end]
    
    # If the window doesn't contain another high-score sentence that was also good, 
    # check if we should add it.
    if len(scored_indices) > 1:
        second_score, second_idx = scored_indices[1]
        if second_score >= best_score * 0.8 and second_idx not in range(start, end):
            # Add second best match too
            s2 = max(0, second_idx)
            e2 = min(len(sentences), second_idx + 3)
            result_sentences.append("...")
            result_sentences.extend(sentences[s2:e2])

    answer_text = " ".join(result_sentences)
    
    # Final check: if the answer text is just the same as an intent word + colon, it's a header.
    # We already took a window, so it should be fine now.

    return f"{answer_text}\n\n---"

def generate_summary(document_text: str) -> str:
    if not document_text:
        return "No document text available."
    sentences = re.split(r'(?<=[.!?])\s+|\n', document_text)
    sentences = [s.strip() for s in sentences if s.strip()]
    if len(sentences) <= 5:
        return " ".join(sentences)
    return " ".join([sentences[0], sentences[1], "...", sentences[len(sentences)//2], "...", sentences[-1]])
