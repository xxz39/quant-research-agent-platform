from typing import TypeVar

from app.agents.base import BaseAgent


AgentType = TypeVar("AgentType", bound=type[BaseAgent])


class AgentRegistry:
    _agents: dict[str, type[BaseAgent]] = {}

    @classmethod
    def register(cls, name: str):
        normalized_name = name.strip()
        if not normalized_name:
            raise ValueError("Agent name must not be empty.")

        def decorator(agent_class: AgentType) -> AgentType:
            if normalized_name in cls._agents:
                raise ValueError(f"Agent '{normalized_name}' is already registered.")
            cls._agents[normalized_name] = agent_class
            return agent_class

        return decorator

    @classmethod
    def get(cls, name: str) -> type[BaseAgent]:
        try:
            return cls._agents[name]
        except KeyError as exc:
            raise KeyError(f"Agent '{name}' is not registered.") from exc

    @classmethod
    def create(cls, name: str) -> BaseAgent:
        agent_class = cls.get(name)
        return agent_class()

    @classmethod
    def list_agents(cls) -> list[str]:
        return sorted(cls._agents)

    @classmethod
    def clear(cls) -> None:
        cls._agents.clear()
