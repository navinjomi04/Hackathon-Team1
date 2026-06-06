from dataclasses import dataclass


@dataclass
class TimelineEvent:
    timestamp: str
    event: str
