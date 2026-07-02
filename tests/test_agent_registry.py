from typing import Any

import pytest

from app.agents import AgentRegistry, ResearchAgent
from app.agents.base import BaseAgent


@pytest.fixture(autouse=True)
def clean_registry() -> None:
    AgentRegistry.clear()
    yield
    AgentRegistry.clear()
    AgentRegistry.register("research")(ResearchAgent)


class ExampleAgent(BaseAgent):
    def run(self, task: dict[str, Any]) -> dict[str, Any]:
        return {
            "status": "success",
            "agent": "example",
            "task": task,
        }


def test_agent_can_be_registered_and_queried() -> None:
    AgentRegistry.register("example")(ExampleAgent)

    assert AgentRegistry.get("example") is ExampleAgent
    assert AgentRegistry.list_agents() == ["example"]


def test_agent_can_be_created_and_run() -> None:
    AgentRegistry.register("example")(ExampleAgent)
    task = {"task_type": "factor_analysis", "parameters": {"factor_name": "demo"}}

    agent = AgentRegistry.create("example")
    result = agent.run(task)

    assert isinstance(agent, ExampleAgent)
    assert result == {
        "status": "success",
        "agent": "example",
        "task": task,
    }


def test_duplicate_registration_raises_clear_error() -> None:
    AgentRegistry.register("example")(ExampleAgent)

    with pytest.raises(ValueError, match="already registered"):
        AgentRegistry.register("example")(ExampleAgent)


def test_unregistered_agent_lookup_raises_clear_error() -> None:
    with pytest.raises(KeyError, match="not registered"):
        AgentRegistry.get("missing")


def test_research_agent_registration_and_run() -> None:
    AgentRegistry.register("research")(ResearchAgent)
    task = {"task_type": "factor_analysis", "parameters": {"factor_name": "demo"}}

    result = AgentRegistry.create("research").run(task)

    assert "research" in AgentRegistry.list_agents()
    assert result == {
        "status": "success",
        "agent": "research",
        "task": task,
    }
