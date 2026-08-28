from dataclasses import dataclass

from mythara.assistant.service import OwnerObjective
from mythara.missions.schemas import ApprovalState, Mission


@dataclass(frozen=True)
class BrainPlan:
    objective: OwnerObjective
    decision: str
    required_capabilities: tuple[str, ...]
    approval_state: ApprovalState
    mission: Mission | None
    next_best_action: str


class AutonomousBrain:
    """Phase 1 planning brain. It plans honestly and does not fake execution."""

    def plan(self, objective: OwnerObjective) -> BrainPlan:
        approval_state = ApprovalState.PENDING_APPROVAL if objective.requires_approval else ApprovalState.NOT_REQUIRED
        mission = None
        decision = "direct_response"
        next_action = "Answer directly."
        if objective.requires_mission:
            decision = "create_mission"
            mission = Mission(
                objective=objective.raw_text,
                desired_outcome=f"Complete owner request: {objective.requested_action}",
                agents=list(objective.required_capabilities),
                tasks=[f"Handle capability: {cap}" for cap in objective.required_capabilities],
                approval_state=approval_state,
                follow_up=["Execute through orchestrator after required approvals and resource checks."],
            )
            next_action = "Route mission to orchestrator."
        return BrainPlan(objective, decision, objective.required_capabilities, approval_state, mission, next_action)
