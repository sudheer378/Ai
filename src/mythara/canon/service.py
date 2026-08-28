from dataclasses import dataclass
from enum import IntEnum, StrEnum


class AuthorityLevel(IntEnum):
    AI_INFERENCE = 1
    AGENT_EXPERIENCE = 2
    VERIFIED_MEMORY = 3
    APPROVED_KNOWLEDGE = 4
    OFFICIAL_BIBLE = 5
    LOCKED_CANON = 6


class CanonStatus(StrEnum):
    EXPLICIT = "explicit"
    INFERRED = "inferred"
    SUGGESTED = "suggested"
    APPROVED = "approved"
    CANON = "canon"
    LOCKED = "locked"


@dataclass(frozen=True)
class CanonClaim:
    entity_id: str
    field: str
    value: str
    authority: AuthorityLevel
    source: str
    status: CanonStatus


@dataclass(frozen=True)
class CanonConflict:
    incoming: CanonClaim
    existing: CanonClaim
    resolution: str


class CanonRegistry:
    def __init__(self) -> None:
        self._claims: dict[tuple[str, str], CanonClaim] = {}

    def add_claim(self, claim: CanonClaim) -> CanonConflict | None:
        key = (claim.entity_id, claim.field)
        existing = self._claims.get(key)
        if existing and existing.value != claim.value and existing.authority >= claim.authority:
            return CanonConflict(incoming=claim, existing=existing, resolution="protect_existing_and_request_resolution")
        self._claims[key] = claim
        return None
