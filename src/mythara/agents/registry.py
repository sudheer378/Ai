from dataclasses import dataclass
from enum import StrEnum


class AgentCategory(StrEnum):
    CORE = "core"
    SPECIALIST_CREATIVE = "specialist_creative"


@dataclass(frozen=True)
class AgentDefinition:
    id: int
    name: str
    category: AgentCategory
    capabilities: tuple[str, ...]


CORE_AGENTS: tuple[AgentDefinition, ...] = (
    AgentDefinition(1, "CEO Agentic Strategist", AgentCategory.CORE, ("strategy", "valuation")),
    AgentDefinition(2, "Franchise Growth Agent", AgentCategory.CORE, ("franchise", "ip_expansion")),
    AgentDefinition(3, "Business Agent", AgentCategory.CORE, ("business", "operations")),
    AgentDefinition(4, "Finance & Valuation Agent", AgentCategory.CORE, ("finance", "valuation")),
    AgentDefinition(5, "Market Intelligence Agent", AgentCategory.CORE, ("market_research",)),
    AgentDefinition(6, "Audience Intelligence Agent", AgentCategory.CORE, ("audience",)),
    AgentDefinition(7, "Marketing & Distribution Agent", AgentCategory.CORE, ("marketing",)),
    AgentDefinition(8, "Sales & Partnership Agent", AgentCategory.CORE, ("sales", "partnerships")),
    AgentDefinition(9, "Product & Licensing Agent", AgentCategory.CORE, ("products", "licensing")),
    AgentDefinition(10, "Story Agentic Director", AgentCategory.CORE, ("story", "narrative")),
    AgentDefinition(11, "Character Agentic Architect", AgentCategory.CORE, ("character",)),
    AgentDefinition(12, "Mythral Agentic Architect", AgentCategory.CORE, ("mythral",)),
    AgentDefinition(13, "Realm Agentic Architect", AgentCategory.CORE, ("realm",)),
    AgentDefinition(14, "Artifact Agentic Architect", AgentCategory.CORE, ("artifact",)),
    AgentDefinition(15, "Lore & History Agent", AgentCategory.CORE, ("lore", "timeline")),
    AgentDefinition(16, "Canon Guardian Agent", AgentCategory.CORE, ("canon_validation",)),
    AgentDefinition(17, "Creative Production Agent", AgentCategory.CORE, ("production",)),
    AgentDefinition(18, "Game & Interactive Agent", AgentCategory.CORE, ("games",)),
    AgentDefinition(19, "TCG & Collectibles Agent", AgentCategory.CORE, ("collectibles",)),
    AgentDefinition(20, "Content & Social Agent", AgentCategory.CORE, ("social", "content_plan")),
    AgentDefinition(21, "Research & Knowledge Agent", AgentCategory.CORE, ("research", "knowledge")),
    AgentDefinition(22, "Project & Mission Agent", AgentCategory.CORE, ("mission", "project")),
    AgentDefinition(23, "Analytics & Learning Agent", AgentCategory.CORE, ("analytics", "learning")),
    AgentDefinition(24, "QA, Risk & Compliance Agent", AgentCategory.CORE, ("qa", "risk")),
)

SPECIALIST_CREATIVE_AGENTS: tuple[AgentDefinition, ...] = (
    AgentDefinition(25, "AI Image Agentic Director", AgentCategory.SPECIALIST_CREATIVE, ("image_generation",)),
    AgentDefinition(26, "AI Video Agentic Director", AgentCategory.SPECIALIST_CREATIVE, ("video_generation",)),
    AgentDefinition(27, "AI Voice Agentic Director", AgentCategory.SPECIALIST_CREATIVE, ("voice_generation", "speech_to_text")),
    AgentDefinition(28, "AI Tone Agentic Director", AgentCategory.SPECIALIST_CREATIVE, ("tone_generation",)),
)


class AgentRegistry:
    def __init__(self, agents: tuple[AgentDefinition, ...] = CORE_AGENTS + SPECIALIST_CREATIVE_AGENTS) -> None:
        self._agents = {agent.id: agent for agent in agents}

    def all(self) -> tuple[AgentDefinition, ...]:
        return tuple(self._agents.values())

    def by_capability(self, capability: str) -> tuple[AgentDefinition, ...]:
        return tuple(agent for agent in self._agents.values() if capability in agent.capabilities)

    def require_capability(self, capability: str) -> AgentDefinition:
        matches = self.by_capability(capability)
        if not matches:
            raise LookupError(f"No registered MYTHARA agent supports capability: {capability}")
        return matches[0]
