from dataclasses import dataclass


@dataclass
class InspectorResponse:
    intent: str
    memory_used: bool
    chunks_retrieved: int
    confidence: int
    reasoning_steps: list[str]
