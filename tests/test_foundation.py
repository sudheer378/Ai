from pathlib import Path

from mythara.agents.registry import AgentRegistry
from mythara.app import handle_owner_text
from mythara.bibles.service import BibleIntelligenceEngine
from mythara.canon.service import AuthorityLevel, CanonClaim, CanonRegistry, CanonStatus
from mythara.generation.engines import GenerationRequest, ImageEngine
from mythara.plugins.registry import PluginRegistry
from mythara.providers.router import Capability, CostMode, ProviderProfile, SmartModelRouter
from mythara.system.status import ImplementationStatus


def test_hinglish_instagram_request_becomes_mission_with_agents() -> None:
    result = handle_owner_text("Instagram ke liye next week ka content plan banao.")
    assert result["language"] == "hinglish"
    assert result["intent"] == "social_content_plan"
    assert result["decision"] == "create_mission"
    assert "Content & Social Agent" in result["agents"]


def test_video_request_requires_approval_and_creative_agents() -> None:
    result = handle_owner_text("Generate a Fire Mythral and create a 30-second cinematic trailer for it.")
    assert result["approval_state"] == "PENDING_APPROVAL"
    assert "Mythral Agentic Architect" in result["agents"]
    assert "AI Video Agentic Director" in result["agents"]


def test_agent_registry_contains_28_distinct_agents() -> None:
    agents = AgentRegistry().all()
    assert len(agents) == 28
    assert len({agent.name for agent in agents}) == 28


def test_bible_import_detects_family_volume_and_rules() -> None:
    bible = BibleIntelligenceEngine().import_text("MDB-V01\nChapter 1\nSection Fire\nRule Mythrals require canon QA", source="MDB-V01.txt")
    assert bible.family_code == "MDB"
    assert bible.volume_code == "V01"
    assert bible.rules == ["Rule Mythrals require canon QA"]


def test_canon_conflict_protects_higher_authority() -> None:
    registry = CanonRegistry()
    existing = CanonClaim(entity_id="fire", field="color", value="red", authority=AuthorityLevel.LOCKED_CANON, source="canon", status=CanonStatus.LOCKED)
    incoming = CanonClaim(entity_id="fire", field="color", value="blue", authority=AuthorityLevel.AI_INFERENCE, source="agent", status=CanonStatus.INFERRED)
    assert registry.add_claim(existing) is None
    conflict = registry.add_claim(incoming)
    assert conflict is not None
    assert conflict.resolution == "protect_existing_and_request_resolution"


def test_model_router_blocks_paid_provider_in_free_only_mode() -> None:
    router = SmartModelRouter([ProviderProfile(name="OpenAI", capabilities={Capability.IMAGE}, estimated_cost_usd=1.0)])
    decision = router.select(Capability.IMAGE, cost_mode=CostMode.FREE_ONLY)
    assert decision.provider is None
    assert "FREE_ONLY" in decision.reason


def test_generation_engine_is_honest_stub() -> None:
    result = ImageEngine().generate(GenerationRequest(prompt="Fire Mythral"))
    assert result.status == ImplementationStatus.REQUIRES_MODEL_OR_PROVIDER


def test_plugin_discovery_validates_manifest(tmp_path: Path) -> None:
    plugin_dir = tmp_path / "plugins" / "image" / "demo"
    plugin_dir.mkdir(parents=True)
    (plugin_dir / "plugin.json").write_text('{"id":"demo","name":"Demo","version":"0.1.0","category":"image","capabilities":["image_generation"]}')
    registry = PluginRegistry()
    plugins = registry.discover(tmp_path / "plugins")
    assert len(plugins) == 1
    assert registry.by_capability("image_generation")[0].id == "demo"
