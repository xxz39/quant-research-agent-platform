from typing import Any

from app.agents.base import BaseAgent
from app.agents.registry import AgentRegistry


@AgentRegistry.register("research")
class ResearchAgent(BaseAgent):
    def run(self, task: dict[str, Any]) -> dict[str, Any]:
        return {
            "status": "success",
            "agent": "research",
            "task": task,
        }
