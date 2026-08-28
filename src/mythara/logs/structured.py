import json
import logging
from typing import Any

from mythara.security.secrets import redact_env


class JsonFormatter(logging.Formatter):
    def format(self, record: logging.LogRecord) -> str:
        payload: dict[str, Any] = {"level": record.levelname, "message": record.getMessage(), "logger": record.name}
        safe_payload = {key: redact_env(key, str(value)) for key, value in payload.items()}
        return json.dumps(safe_payload)
