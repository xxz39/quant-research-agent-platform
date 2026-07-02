# Quant Research Agent Platform

A minimal investment research agent platform skeleton. The current phase focuses on a runnable FastAPI backend, a minimal Streamlit frontend, a small agent abstraction, and automated tests.

## Current Project Structure

```text
app/
  main.py
  api/
    health.py
    agents.py
  agents/
    base.py
    registry.py
    research.py
  core/
    config.py
frontend/
  streamlit_app.py
tests/
  test_health.py
  test_agent_registry.py
.env.example
requirements.txt
README.md
```

Some first-stage placeholder folders are still present, including `configs/`, `docs/`, `research_modules/`, and empty specialized agent files. They are intentionally kept for later phases.

## Environment Setup

```bash
pip install -r requirements.txt
```

Copy `.env.example` to `.env` for local overrides when needed. Do not commit `.env`.

## Run FastAPI

```bash
uvicorn app.main:app --reload
```

Useful URLs:

```text
http://127.0.0.1:8000/
http://127.0.0.1:8000/health
http://127.0.0.1:8000/agents
http://127.0.0.1:8000/docs
```

Example agent run request:

```bash
curl -X POST http://127.0.0.1:8000/agents/research/run \
  -H "Content-Type: application/json" \
  -d "{\"task_type\":\"factor_analysis\",\"parameters\":{\"factor_name\":\"satd_sell_high_vol10_l2\"}}"
```

## Run Streamlit

```bash
streamlit run frontend/streamlit_app.py
```

## Run Tests

```bash
pytest -v
```

## Implemented Features

- FastAPI application entrypoint
- `GET /` root endpoint
- `GET /health` health check
- `GET /agents` registered agent listing
- `POST /agents/{agent_name}/run` agent execution endpoint
- `BaseAgent` abstract interface
- `AgentRegistry` registration and creation mechanism
- Minimal `ResearchAgent`
- Streamlit placeholder workspace
- Pydantic settings loaded from environment or `.env`
- Basic API and registry tests

## Later Phases

- PostgreSQL integration
- SQLAlchemy models and Alembic migrations
- Redis and Celery task execution
- Docker Compose runtime
- Research task data model
- Real factor, backtest, risk, and report generation logic
