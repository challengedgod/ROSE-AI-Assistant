import os
from contextlib import asynccontextmanager
from typing import Optional, AsyncIterator
import uuid

from fastapi import FastAPI, HTTPException, WebSocket, WebSocketDisconnect
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from langchain_core.messages import HumanMessage

from rose.graph import rose_graph
from rose.core.config import settings
from rose.core.state import AgentState, TaskStatus


@asynccontextmanager
async def lifespan(app: FastAPI) -> AsyncIterator[None]:
    # Ensure workspace dirs exist
    os.makedirs("/tmp/rose_workspace", exist_ok=True)
    yield


app = FastAPI(
    title=settings.app_name,
    version=settings.app_version,
    lifespan=lifespan,
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


class ChatRequest(BaseModel):
    message: str
    session_id: Optional[str] = None
    task_id: Optional[str] = None


class ChatResponse(BaseModel):
    session_id: str
    task_id: str
    response: str
    status: str
    confidence: Optional[float] = None
    sources: list = []


def _build_initial_state(message: str, task_id: str) -> AgentState:
    return {
        "messages": [HumanMessage(content=message)],
        "task_id": task_id,
        "task_objective": message,
        "task_status": TaskStatus.PENDING,
        "subtasks": [],
        "current_subtask": None,
        "plan": None,
        "plan_steps": [],
        "completed_steps": [],
        "sources": [],
        "evidence": [],
        "findings": [],
        "tool_results": [],
        "errors": [],
        "retry_count": 0,
        "verification_required": False,
        "verification_result": None,
        "confidence_score": None,
        "pending_approval": None,
        "approved_actions": [],
        "final_answer": None,
        "citations": [],
    }


@app.get("/health")
async def health_check():
    return {"status": "ok", "app": settings.app_name, "version": settings.app_version}


@app.post("/chat", response_model=ChatResponse)
async def chat(request: ChatRequest):
    session_id = request.session_id or str(uuid.uuid4())
    task_id = request.task_id or str(uuid.uuid4())

    initial_state = _build_initial_state(request.message, task_id)

    try:
        result = rose_graph.invoke(initial_state)

        # Extract the last AI message
        messages = result.get("messages", [])
        response_text = ""
        for msg in reversed(messages):
            if hasattr(msg, "content") and msg.content and not hasattr(msg, "tool_calls"):
                response_text = msg.content
                break

        return ChatResponse(
            session_id=session_id,
            task_id=task_id,
            response=response_text or "Task completed.",
            status=result.get("task_status", TaskStatus.DONE),
            confidence=result.get("confidence_score"),
            sources=result.get("sources", []),
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.websocket("/ws/{session_id}")
async def websocket_endpoint(websocket: WebSocket, session_id: str):
    await websocket.accept()
    try:
        while True:
            data = await websocket.receive_json()
            message = data.get("message", "")
            task_id = str(uuid.uuid4())

            initial_state = _build_initial_state(message, task_id)

            try:
                # Stream the graph execution
                async for event in rose_graph.astream(initial_state):
                    for node_name, node_output in event.items():
                        messages = node_output.get("messages", [])
                        for msg in messages:
                            if hasattr(msg, "content") and msg.content:
                                await websocket.send_json({
                                    "type": "token",
                                    "node": node_name,
                                    "content": msg.content,
                                })

                await websocket.send_json({"type": "done", "task_id": task_id})
            except Exception as e:
                await websocket.send_json({"type": "error", "message": str(e)})

    except WebSocketDisconnect:
        pass
