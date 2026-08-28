from dataclasses import dataclass, field
from datetime import UTC, datetime
from enum import StrEnum
from uuid import uuid4

from mythara.canon.service import AuthorityLevel


class MemoryScope(StrEnum):
    OWNER = "owner"
    AGENT = "agent"
    SHARED = "shared_mythara"
    MISSION = "mission"
    PROJECT = "project"
    RELATIONSHIP = "relationship"
    PREFERENCE = "preference"
    DECISION = "decision"
    LESSON = "lesson"
    SUCCESS = "success"
    FAILURE = "failure"


@dataclass(frozen=True)
class MemoryRecord:
    scope: MemoryScope
    content: str
    source: str
    id: str = field(default_factory=lambda: f"memory_{uuid4().hex}")
    authority: AuthorityLevel = AuthorityLevel.VERIFIED_MEMORY
    relevance: float = 1.0
    version: int = 1
    created_at: datetime = field(default_factory=lambda: datetime.now(UTC))


class InMemoryMemoryStore:
    def __init__(self) -> None:
        self._records: list[MemoryRecord] = []

    def store(self, record: MemoryRecord) -> MemoryRecord:
        self._records.append(record)
        return record

    def retrieve(self, query: str, *, scope: MemoryScope | None = None, limit: int = 5) -> tuple[MemoryRecord, ...]:
        terms = set(query.lower().split())
        records = [record for record in self._records if scope is None or record.scope == scope]
        ranked = sorted(records, key=lambda record: len(terms.intersection(record.content.lower().split())) * record.relevance, reverse=True)
        return tuple(ranked[:limit])
