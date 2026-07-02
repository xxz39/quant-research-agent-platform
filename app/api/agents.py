from typing import Any

from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, Field

from app.agents import AgentRegistry


router = APIRouter(prefix="/agents", tags=["agents"])


class AgentTaskRequest(BaseModel):
    task_type: str = Field(..., min_length=1)
    parameters: dict[str, Any] = Field(default_factory=dict)


@router.get("")
def list_agents() -> dict[str, list[str]]:
    return {"agents": AgentRegistry.list_agents()}


@router.post("/{agent_name}/run")
def run_agent(agent_name: str, request: AgentTaskRequest) -> dict[str, Any]:
    try:
        agent = AgentRegistry.create(agent_name)
    except KeyError as exc:
        raise HTTPException(status_code=404, detail=str(exc)) from exc

    return agent.run(request.model_dump())
