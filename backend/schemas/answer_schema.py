from dataclasses import dataclass


@dataclass
class AnswerResponse:
    answer: str
    sources: list[str]
    confidence: int
