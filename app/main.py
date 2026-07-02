from fastapi import FastAPI

from app.api.agents import router as agents_router
from app.api.health import router as health_router
from app.core.config import get_settings


settings = get_settings()

app = FastAPI(
    title=settings.app_name,
    version=settings.app_version,
    debug=settings.debug,
)


@app.get("/")
def read_root() -> dict[str, str]:
    return {
        "service": "quant-research-agent-platform",
        "message": "Quant Research Agent Platform API",
    }


app.include_router(health_router)
app.include_router(agents_router)
