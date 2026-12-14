from dataclasses import dataclass

from app.languages import get_language


@dataclass
class LearnerProfile:
    target_language: str
    explanation_language: str
    level: str

    def __post_init__(self):
        language = get_language(self.target_language)

        if self.level not in language.supported_levels:
            raise ValueError(
                f"Level {self.level} is not supported "
                f"for {language.name}."
            )