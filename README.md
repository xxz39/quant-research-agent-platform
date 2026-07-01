# Quant Research Agent Platform

A modular investment research agent platform for factor research, document analysis, backtesting, risk analysis, and report generation.

## Project Positioning

This project aims to build a local investment research agent workspace. It is not a simple chatbot, but a modular research workflow platform.

The platform is designed to support:

- Research task management
- Document and report analysis
- Factor research and factor evaluation
- Backtesting
- Risk exposure analysis
- Report generation
- Multi-agent research workflow orchestration

## Architecture

The initial architecture includes:

- Backend: FastAPI
- Frontend: Streamlit
- Database: PostgreSQL
- Cache / Task Queue: Redis
- Async Tasks: Celery
- Research Modules: factor research, backtesting, risk model, document analysis
- Agent Framework: controller agent and specialized research agents

## Project Structure

```text
app/                FastAPI backend and agent system
frontend/           Streamlit frontend workspace
research_modules/   Factor research, backtesting, risk model, document analysis
configs/            Configuration files
scripts/            Utility scripts
tests/              Test files
docs/               Architecture and development documents