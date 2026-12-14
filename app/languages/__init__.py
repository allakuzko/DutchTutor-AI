from app.languages.config import DUTCH, ENGLISH, LanguageConfig


LANGUAGES: dict[str, LanguageConfig] = {
    DUTCH.code: DUTCH,
    ENGLISH.code: ENGLISH
}


def get_language(code: str) -> LanguageConfig:
    language = LANGUAGES.get(code.lower())

    if language is None:
        raise ValueError(f"Unsupported language: {code}")

    return language