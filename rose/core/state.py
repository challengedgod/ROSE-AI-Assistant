from typing import TypedDict, Annotated, List, Optional, Any
from langgraph.graph.message import add_messages
from langchain_core.messages import BaseMessage
import operator
from datetime import datetime


class AgentState(TypedDict):
    # Conversation
    messages: Annotated[list[BaseMessage], add_messages]

    # Task management
    task_id: Optional[str]
    task_objective: Optional[str]
    task_status: str  # pending, planning, running, verifying, done, failed
    subtasks: List[dict]
    current_subtask: Optional[str]

    # Planning
    plan: Optional[str]
    plan_steps: List[str]
    completed_steps: List[str]

    # Research context
    sources: List[dict]
    evidence: List[dict]
    findings: List[str]

    # Execution context
    tool_results: List[dict]
    errors: List[str]
    retry_count: int

    # Verification
    verification_required: bool
    verification_result: Optional[dict]
    confidence_score: Optional[float]

    # Security
    pending_approval: Optional[dict]
    approved_actions: List[str]

    # Output
    final_answer: Optional[str]
    citations: List[dict]


class TaskStatus:
    PENDING = "pending"
    PLANNING = "planning"
    RUNNING = "running"
    VERIFYING = "verifying"
    DONE = "done"
    FAILED = "failed"
    AWAITING_APPROVAL = "awaiting_approval"
