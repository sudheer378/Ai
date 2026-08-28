from dataclasses import dataclass, field
from datetime import UTC, datetime
from uuid import uuid4


@dataclass(frozen=True)
class AssetMetadata:
    type: str
    asset_id: str = field(default_factory=lambda: f"asset_{uuid4().hex}")
    project: str | None = None
    mission: str | None = None
    character: str | None = None
    mythral: str | None = None
    realm: str | None = None
    artifact: str | None = None
    story: str | None = None
    episode: str | None = None
    scene: str | None = None
    style: str | None = None
    model: str | None = None
    provider: str | None = None
    plugin: str | None = None
    prompt: str | None = None
    generation_parameters: dict[str, str] = field(default_factory=dict)
    version: int = 1
    creation_time: datetime = field(default_factory=lambda: datetime.now(UTC))
    cost: float | None = None
    approval_status: str = "NOT_REQUIRED"
    canon_status: str = "suggested"
    parent_asset: str | None = None
    derivative_assets: list[str] = field(default_factory=list)
