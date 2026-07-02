from abc import ABC, abstractmethod
from typing import Any


class BaseAgent(ABC):
    """Abstract interface shared by all research agents."""

    @abstractmethod
    def run(self, task: dict[str, Any]) -> dict[str, Any]:
        """Execute a standardized task and return a standardized result."""
        raise NotImplementedError
