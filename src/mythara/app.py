from mythara.assistant.service import MytharaAssistant
from mythara.brain.service import AutonomousBrain
from mythara.orchestrator.service import AgenticOrchestrator


def handle_owner_text(text: str) -> dict[str, object]:
    assistant = MytharaAssistant()
    brain = AutonomousBrain()
    orchestrator = AgenticOrchestrator()
    objective = assistant.understand(text)
    plan = brain.plan(objective)
    if plan.mission is None:
        return {"objective": objective.raw_text, "decision": plan.decision, "next_best_action": plan.next_best_action}
    orchestration = orchestrator.prepare(plan)
    return {
        "objective": objective.raw_text,
        "language": objective.language,
        "intent": objective.intent,
        "decision": plan.decision,
        "approval_state": plan.approval_state,
        "execution_state": orchestration.status,
        "agents": [agent.name for agent in orchestration.selected_agents],
        "notes": list(orchestration.notes),
        "next_best_action": plan.next_best_action,
    }
