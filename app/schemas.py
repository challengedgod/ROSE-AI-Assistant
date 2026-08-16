from pydantic import BaseModel


class HealthResponse(BaseModel):
    status: str
    service: str


class SystemInfo(BaseModel):
    name: str
    version: str
    capabilities: list[str]


class TaskCreate(BaseModel):
    objective: str


class TaskRead(BaseModel):
    id: int
    objective: str
    status: str


class TaskUpdate(BaseModel):
    status: str
