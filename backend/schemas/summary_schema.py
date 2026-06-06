from dataclasses import dataclass


@dataclass
class SummaryResponse:
    summary: str
    topics: list[str]
    keywords: list[str]
