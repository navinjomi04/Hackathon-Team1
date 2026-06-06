from __future__ import annotations
import re
from collections import Counter
import math

# A more robust Pure-Python Keyword-based vectorizer (TF-IDF inspired)
# This is much better than character frequencies for university administrative documents.

_VOCAB: dict[str, int] = {}
_IDF: dict[str, float] = {}

def _tokenize(text: str) -> list[str]:
    # Lowercase and remove non-alphanumeric
    return re.findall(r'\w+', text.lower())

def update_vocabulary(all_chunks: list[str]) -> None:
    global _VOCAB, _IDF
    all_tokens = [_tokenize(chunk) for chunk in all_chunks]
    unique_tokens = sorted(list(set(token for tokens in all_tokens for token in tokens)))
    _VOCAB = {token: i for i, token in enumerate(unique_tokens)}
    
    num_docs = len(all_chunks)
    doc_counts = Counter()
    for tokens in all_tokens:
        for token in set(tokens):
            doc_counts[token] += 1
            
    _IDF = {
        token: math.log((num_docs + 1) / (count + 1)) + 1 
        for token, count in doc_counts.items()
    }

def _get_vector(text: str) -> list[float]:
    if not _VOCAB:
        return [0.0] * 128 # Fallback
    
    tokens = _tokenize(text)
    counts = Counter(tokens)
    vector = [0.0] * len(_VOCAB)
    
    for token, count in counts.items():
        if token in _VOCAB:
            # TF * IDF
            tf = count / len(tokens) if tokens else 0
            vector[_VOCAB[token]] = tf * _IDF.get(token, 1.0)
            
    return vector

def generate_embeddings(chunks: list[str]) -> list[list[float]]:
    # In a real system, we'd update vocab as we go. 
    # Here we'll ensure the vector store calls update_vocabulary.
    return [_get_vector(chunk) for chunk in chunks]
