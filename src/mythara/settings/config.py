import os
from dataclasses import dataclass
from functools import lru_cache
from pathlib import Path


@dataclass(frozen=True)
class Settings:
    env: str = os.getenv("MYTHARA_ENV", "development")
    data_dir: Path = Path(os.getenv("MYTHARA_DATA_DIR", ".mythara_data"))
    plugin_dir: Path = Path(os.getenv("MYTHARA_PLUGIN_DIR", "plugins"))
    cost_mode: str = os.getenv("MYTHARA_COST_MODE", "APPROVAL_REQUIRED")
    default_daily_budget_usd: float = float(os.getenv("MYTHARA_DEFAULT_DAILY_BUDGET_USD", "0"))


@lru_cache
def get_settings() -> Settings:
    return Settings()
