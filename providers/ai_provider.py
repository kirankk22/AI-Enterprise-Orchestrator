from abc import ABC, abstractmethod


class AIProvider(ABC):
    """
    Base interface for all AI providers.
    """

    @abstractmethod
    def connect(self) -> None:
        """Connect to the AI provider."""
        pass

    @abstractmethod
    def ask(
        self,
        prompt: str,
        system_prompt: str | None = None,
        max_tokens: int = 1000,
        temperature: float = 0.2,
    ) -> str:
        """Send a prompt to the AI provider."""
        pass
