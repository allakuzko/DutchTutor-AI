from dataclasses import dataclass


@dataclass(frozen=True)
class LanguageConfig:
    code: str
    name: str
    native_name: str
    supported_levels: tuple[str, ...]


DUTCH = LanguageConfig(
    code="nl",
    name="Dutch",
    native_name="Nederlands",
    supported_levels=("A0", "A1", "A2", "B1", "B2")
)

ENGLISH = LanguageConfig(
    code="en",
    name="English",
    native_name="English",
    supported_levels=("A0", "A1", "A2", "B1", "B2", "C1", "C2")
)
