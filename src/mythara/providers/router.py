from dataclasses import dataclass, field
from enum import StrEnum


class CostMode(StrEnum):
    FREE_ONLY = "FREE_ONLY"
    BUDGET_LIMITED = "BUDGET_LIMITED"
    APPROVAL_REQUIRED = "APPROVAL_REQUIRED"
    AUTO_OPTIMIZE = "AUTO_OPTIMIZE"
    PREMIUM_QUALITY = "PREMIUM_QUALITY"
    EMERGENCY_FALLBACK = "EMERGENCY_FALLBACK"


class Capability(StrEnum):
    TEXT = "text"
    REASONING = "reasoning"
    IMAGE = "image"
    VIDEO = "video"
    VOICE = "voice"
    TONE = "tone"
    EMBEDDING = "embedding"


@dataclass(frozen=True)
class ProviderProfile:
    name: str
    route_type: str = "direct"
    capabilities: set[Capability] = field(default_factory=set)
    healthy: bool = True
    requires_api_key: bool = True
    estimated_cost_usd: float | None = None


@dataclass(frozen=True)
class RouteDecision:
    reason: str
    provider: str | None = None
    model: str | None = None
    route: str | None = None
    estimated_cost_usd: float | None = None
    fallback: str | None = None
    requires_approval: bool = False


class SmartModelRouter:
    def __init__(self, providers: list[ProviderProfile]) -> None:
        self.providers = providers

    def select(self, capability: Capability, *, cost_mode: CostMode = CostMode.APPROVAL_REQUIRED) -> RouteDecision:
        candidates = [provider for provider in self.providers if provider.healthy and capability in provider.capabilities]
        if not candidates:
            return RouteDecision(reason=f"No healthy provider supports {capability}.")
        selected = min(candidates, key=lambda provider: provider.estimated_cost_usd if provider.estimated_cost_usd is not None else 999999)
        if cost_mode == CostMode.FREE_ONLY and (selected.estimated_cost_usd or 0) > 0:
            return RouteDecision(reason="Paid provider blocked by FREE_ONLY policy.", fallback="Configure a free/local provider.")
        requires_approval = cost_mode == CostMode.APPROVAL_REQUIRED and selected.estimated_cost_usd is not None and selected.estimated_cost_usd > 0
        return RouteDecision(
            provider=selected.name,
            route=selected.route_type,
            reason="Selected lowest-cost healthy capable provider.",
            estimated_cost_usd=selected.estimated_cost_usd,
            requires_approval=requires_approval,
        )
