from abc import ABC, abstractmethod


class AIProvider(ABC):
    """Abstract base class for AI commit message providers."""

    def __init__(self, api_key: str) -> None:
        self.api_key = api_key

    @abstractmethod
    def generate_commit(self, diff: str) -> str:
        """Generate a conventional commit message from a git diff.

        Args:
            diff: The git diff string.

        Returns:
            The generated commit message.
        """
        pass
