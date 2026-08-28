import re
from dataclasses import dataclass, field


@dataclass(frozen=True)
class BibleVolume:
    family_code: str
    volume_code: str
    identifier: str
    source: str
    chapters: list[str] = field(default_factory=list)
    sections: list[str] = field(default_factory=list)
    rules: list[str] = field(default_factory=list)
    definitions: list[str] = field(default_factory=list)


class BibleIntelligenceEngine:
    volume_pattern = re.compile(r"\b(?P<family>[A-Z]{2,5})-(?P<volume>V\d{2})\b")

    def import_text(self, text: str, *, source: str) -> BibleVolume:
        match = self.volume_pattern.search(text) or self.volume_pattern.search(source)
        if not match:
            raise ValueError("Could not detect Bible family and volume code such as MDB-V01.")
        lines = [line.strip() for line in text.splitlines() if line.strip()]
        family = match.group("family")
        volume = match.group("volume")
        return BibleVolume(
            family_code=family,
            volume_code=volume,
            identifier=f"{family}-{volume}",
            chapters=[line for line in lines if line.lower().startswith("chapter")],
            sections=[line for line in lines if line.lower().startswith("section")],
            rules=[line for line in lines if line.lower().startswith("rule")],
            definitions=[line for line in lines if line.lower().startswith("definition")],
            source=source,
        )
