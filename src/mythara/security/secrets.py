SECRET_MARKERS = ("KEY", "TOKEN", "SECRET", "PASSWORD")


def redact_env(name: str, value: str | None) -> str | None:
    if value is None:
        return None
    if any(marker in name.upper() for marker in SECRET_MARKERS):
        return "***REDACTED***"
    return value
