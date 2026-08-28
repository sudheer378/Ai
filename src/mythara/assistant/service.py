from dataclasses import dataclass, field


@dataclass(frozen=True)
class OwnerObjective:
    raw_text: str
    language: str
    intent: str
    entities: dict[str, str] = field(default_factory=dict)
    requested_action: str = "answer"
    priority: str = "normal"
    required_capabilities: tuple[str, ...] = ()
    requires_mission: bool = False
    requires_approval: bool = False


class MytharaAssistant:
    """Owner-facing assistant that converts natural language into structured objectives."""

    def understand(self, text: str) -> OwnerObjective:
        lowered = text.lower()
        language = "hinglish" if any(word in lowered for word in ("ke liye", "banao", "karo")) else "english"
        capabilities: list[str] = []
        entities: dict[str, str] = {}
        intent = "general"
        action = "answer"
        requires_mission = False
        requires_approval = False

        if "instagram" in lowered:
            intent = "social_content_plan"
            action = "create_plan"
            entities["platform"] = "instagram"
            capabilities.extend(["content_plan", "audience", "marketing", "analytics"])
            requires_mission = True
        if "mythral" in lowered:
            intent = "mythral_creation"
            action = "create_mythral"
            capabilities.extend(["mythral", "canon_validation", "qa"])
            requires_mission = True
        if "trailer" in lowered or "video" in lowered:
            intent = "creative_video"
            action = "create_video_plan"
            capabilities.extend(
                ["story", "production", "image_generation", "video_generation", "voice_generation", "tone_generation", "canon_validation", "qa"]
            )
            requires_mission = True
            requires_approval = True
        if not capabilities:
            capabilities = ["research"] if "research" in lowered else []

        return OwnerObjective(
            raw_text=text,
            language=language,
            intent=intent,
            entities=entities,
            requested_action=action,
            required_capabilities=tuple(dict.fromkeys(capabilities)),
            requires_mission=requires_mission,
            requires_approval=requires_approval,
        )
