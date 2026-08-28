from dataclasses import dataclass, field
from datetime import UTC, datetime
from enum import StrEnum
from uuid import uuid4


class ApprovalState(StrEnum):
    NOT_REQUIRED = "NOT_REQUIRED"
    PENDING_APPROVAL = "PENDING_APPROVAL"
    APPROVED = "APPROVED"
    REJECTED = "REJECTED"
    EXPIRED = "EXPIRED"


class ExecutionState(StrEnum):
    PLANNED = "PLANNED"
    READY = "READY"
    BLOCKED = "BLOCKED"
    COMPLETED = "COMPLETED"


@dataclass(frozen=True)
class Mission:
    objective: str
    id: str = field(default_factory=lambda: f"mission_{uuid4().hex}")
    desired_outcome: str | None = None
    priority: str = "normal"
    deadline: datetime | None = None
    constraints: list[str] = field(default_factory=list)
    context: dict[str, str] = field(default_factory=dict)
    required_knowledge: list[str] = field(default_factory=list)
    required_bibles: list[str] = field(default_factory=list)
    required_canon: list[str] = field(default_factory=list)
    agents: list[str] = field(default_factory=list)
    tasks: list[str] = field(default_factory=list)
    dependencies: list[str] = field(default_factory=list)
    handoffs: list[str] = field(default_factory=list)
    tools: list[str] = field(default_factory=list)
    plugins: list[str] = field(default_factory=list)
    models: list[str] = field(default_factory=list)
    cost_estimate_usd: float | None = None
    approval_state: ApprovalState = ApprovalState.NOT_REQUIRED
    execution_state: ExecutionState = ExecutionState.PLANNED
    results: list[str] = field(default_factory=list)
    qa: list[str] = field(default_factory=list)
    evaluation: list[str] = field(default_factory=list)
    lessons: list[str] = field(default_factory=list)
    follow_up: list[str] = field(default_factory=list)
    created_at: datetime = field(default_factory=lambda: datetime.now(UTC))

    def with_execution(self, execution_state: ExecutionState, agents: list[str]) -> "Mission":
        return Mission(
            objective=self.objective,
            id=self.id,
            desired_outcome=self.desired_outcome,
            priority=self.priority,
            deadline=self.deadline,
            constraints=self.constraints.copy(),
            context=self.context.copy(),
            required_knowledge=self.required_knowledge.copy(),
            required_bibles=self.required_bibles.copy(),
            required_canon=self.required_canon.copy(),
            agents=agents,
            tasks=self.tasks.copy(),
            dependencies=self.dependencies.copy(),
            handoffs=self.handoffs.copy(),
            tools=self.tools.copy(),
            plugins=self.plugins.copy(),
            models=self.models.copy(),
            cost_estimate_usd=self.cost_estimate_usd,
            approval_state=self.approval_state,
            execution_state=execution_state,
            results=self.results.copy(),
            qa=self.qa.copy(),
            evaluation=self.evaluation.copy(),
            lessons=self.lessons.copy(),
            follow_up=self.follow_up.copy(),
            created_at=self.created_at,
        )
