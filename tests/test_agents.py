import pytest
from unittest.mock import patch, MagicMock


def test_agent_state_initialization():
    from rose.core.state import AgentState, TaskStatus
    # Just verify the state TypedDict can be created
    state: AgentState = {
        "messages": [],
        "task_id": "test-123",
        "task_objective": "Test objective",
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
    assert state["task_id"] == "test-123"
    assert state["task_status"] == TaskStatus.PENDING


def test_task_status_constants():
    from rose.core.state import TaskStatus
    assert TaskStatus.PENDING == "pending"
    assert TaskStatus.DONE == "done"
    assert TaskStatus.FAILED == "failed"
