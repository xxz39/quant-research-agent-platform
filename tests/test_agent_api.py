from fastapi.testclient import TestClient

from app.main import app


client = TestClient(app)


def test_root_returns_200() -> None:
    response = client.get("/")

    assert response.status_code == 200
    assert response.json()["service"] == "quant-research-agent-platform"


def test_list_agents_returns_research() -> None:
    response = client.get("/agents")

    assert response.status_code == 200
    assert response.json() == {"agents": ["research"]}


def test_run_research_agent() -> None:
    task = {
        "task_type": "factor_analysis",
        "parameters": {"factor_name": "satd_sell_high_vol10_l2"},
    }

    response = client.post("/agents/research/run", json=task)

    assert response.status_code == 200
    assert response.json() == {
        "status": "success",
        "agent": "research",
        "task": task,
    }


def test_run_missing_agent_returns_404() -> None:
    response = client.post(
        "/agents/missing/run",
        json={"task_type": "factor_analysis", "parameters": {}},
    )

    assert response.status_code == 404
