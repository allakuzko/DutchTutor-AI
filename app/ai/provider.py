from typing import Protocol, TypeVar
from pydantic import BaseModel


T = TypeVar("T", bound=BaseModel)


class AIProvider(Protocol):

    def generate_text(
        self,
        prompt: str,
        system_instruction: str | None = None
    ) -> str:
        ...

    def generate_structured(
        self,
        prompt: str,
        schema: type[T],
        system_instruction: str | None = None
    ) -> T:
        ...