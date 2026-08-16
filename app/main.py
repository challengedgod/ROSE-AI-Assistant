from fastapi import FastAPI

from app.routers import router as task_router
from app.schemas import HealthResponse, SystemInfo

app = FastAPI(title="ROSE AI Assistant", version="0.1.0")
app.include_router(task_router)


@app.get("/health", response_model=HealthResponse)
def health() -> HealthResponse:
    return HealthResponse(status="ok", service="rose-ai-assistant")


@app.get("/info", response_model=SystemInfo)
def info() -> SystemInfo:
    return SystemInfo(
        name="ROSE AI Assistant",
        version="0.1.0",
        capabilities=[
            "research",
            "diagnostics",
            "computer-control",
            "memory",
            "verification",
        ],
    )
