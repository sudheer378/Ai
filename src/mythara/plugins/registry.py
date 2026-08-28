import json
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any


@dataclass(frozen=True)
class PluginManifest:
    id: str
    name: str
    version: str
    category: str
    description: str = ""
    author: str = ""
    capabilities: list[str] = field(default_factory=list)
    models: list[str] = field(default_factory=list)
    provider: str | None = None
    entrypoint: str | None = None
    configuration: dict[str, str] = field(default_factory=dict)
    permissions: list[str] = field(default_factory=list)
    required_environment_variables: list[str] = field(default_factory=list)
    pricing: dict[str, str] = field(default_factory=dict)
    limits: dict[str, str] = field(default_factory=dict)
    input_schema: dict[str, Any] = field(default_factory=dict)
    output_schema: dict[str, Any] = field(default_factory=dict)
    healthcheck: str | None = None

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> "PluginManifest":
        required = {"id", "name", "version", "category"}
        missing = required.difference(data)
        if missing:
            raise ValueError(f"Missing required plugin manifest fields: {sorted(missing)}")
        return cls(**data)


class PluginRegistry:
    def __init__(self) -> None:
        self._plugins: dict[str, PluginManifest] = {}
        self.errors: list[str] = []

    def discover(self, root: Path) -> tuple[PluginManifest, ...]:
        self._plugins.clear()
        self.errors.clear()
        if not root.exists():
            return ()
        for manifest_path in root.rglob("plugin.json"):
            try:
                manifest = PluginManifest.from_dict(json.loads(manifest_path.read_text()))
            except (json.JSONDecodeError, TypeError, ValueError) as exc:
                self.errors.append(f"{manifest_path}: {exc}")
                continue
            self._plugins[manifest.id] = manifest
        return tuple(self._plugins.values())

    def by_capability(self, capability: str) -> tuple[PluginManifest, ...]:
        return tuple(plugin for plugin in self._plugins.values() if capability in plugin.capabilities)
