from dataclasses import dataclass

from mythara.agents.registry import AgentDefinition, AgentRegistry
from mythara.brain.service import BrainPlan
from mythara.missions.schemas import ExecutionState, Mission


@dataclass(frozen=True)
class OrchestrationResult:
    mission: Mission
    selected_agents: tuple[AgentDefinition, ...]
    status: ExecutionState
    notes: tuple[str, ...]


class AgenticOrchestrator:
    def __init__(self, registry: AgentRegistry | None = None) -> None:
        self.registry = registry or AgentRegistry()

    def prepare(self, plan: BrainPlan) -> OrchestrationResult:
        if plan.mission is None:
            raise ValueError("Orchestration requires a mission plan.")
        selected: list[AgentDefinition] = []
        notes: list[str] = []
        for capability in plan.required_capabilities:
            try:
                selected.append(self.registry.require_capability(capability))
            except LookupError as exc:
                notes.append(str(exc))
        status = ExecutionState.BLOCKED if notes else ExecutionState.READY
        mission = plan.mission.with_execution(status, [agent.name for agent in selected])
        return OrchestrationResult(mission=mission, selected_agents=tuple(selected), status=status, notes=tuple(notes))
