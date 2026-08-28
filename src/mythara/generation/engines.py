from dataclasses import dataclass, field

from mythara.system.status import ImplementationStatus


@dataclass(frozen=True)
class GenerationRequest:
    prompt: str
    style: str | None = None
    metadata: dict[str, str] = field(default_factory=dict)


@dataclass(frozen=True)
class GenerationResult:
    status: ImplementationStatus
    message: str
    asset_id: str | None = None
    provider: str | None = None
    model: str | None = None
    requires_configuration: list[str] = field(default_factory=list)


class ImageEngine:
    def generate(self, request: GenerationRequest) -> GenerationResult:
        return GenerationResult(
            status=ImplementationStatus.REQUIRES_MODEL_OR_PROVIDER,
            message="Image generation interface is ready, but no image provider is configured.",
            requires_configuration=["image provider", "model", "cost policy"],
        )


class VideoEngine:
    def generate(self, request: GenerationRequest) -> GenerationResult:
        return GenerationResult(
            status=ImplementationStatus.REQUIRES_MODEL_OR_PROVIDER,
            message="Video generation interface is ready, but no video provider is configured.",
            requires_configuration=["video provider", "model", "approval policy"],
        )


class VoiceEngine:
    def generate(self, request: GenerationRequest) -> GenerationResult:
        return GenerationResult(
            status=ImplementationStatus.REQUIRES_MODEL_OR_PROVIDER,
            message="Voice generation interface is ready, but no voice provider is configured.",
            requires_configuration=["voice provider", "model"],
        )


class ToneEngine:
    def generate(self, request: GenerationRequest) -> GenerationResult:
        return GenerationResult(
            status=ImplementationStatus.PARTIALLY_IMPLEMENTED, message="Tone requests are represented structurally; provider rendering requires configuration."
        )
