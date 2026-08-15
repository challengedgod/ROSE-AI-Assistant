import pytest
from unittest.mock import patch, MagicMock


def test_filesystem_safe_path():
    from rose.tools.filesystem import _is_safe_path
    assert _is_safe_path("/tmp/rose_workspace/test.txt") is True
    assert _is_safe_path("/etc/passwd") is False
    assert _is_safe_path("/tmp/rose_workspace/../../../etc/passwd") is False


def test_permission_manager_auto_approve():
    from rose.security.permissions import PermissionManager, RiskLevel
    pm = PermissionManager(auto_approve_level=RiskLevel.LOW)
    approved, reason = pm.check_permission("web_search")
    assert approved is True
    assert reason is None


def test_permission_manager_requires_approval():
    from rose.security.permissions import PermissionManager, RiskLevel
    pm = PermissionManager(auto_approve_level=RiskLevel.LOW)
    approved, reason = pm.check_permission("delete_file")
    assert approved is False
    assert reason is not None


def test_permission_manager_manual_approve():
    from rose.security.permissions import PermissionManager, RiskLevel
    pm = PermissionManager(auto_approve_level=RiskLevel.LOW)
    pm.approve("delete_file")
    approved, reason = pm.check_permission("delete_file")
    assert approved is True


def test_confidence_label():
    from rose.core.persona import get_confidence_label
    assert get_confidence_label(0.99) == "Established fact"
    assert get_confidence_label(0.85) == "Strong evidence"
    assert get_confidence_label(0.70) == "Probable"
    assert get_confidence_label(0.50) == "Uncertain"
    assert get_confidence_label(0.30) == "Hypothesis"
    assert get_confidence_label(0.10) == "Speculation"


def test_route_task_coding():
    from rose.core.routing import route_task, TaskType
    assert route_task("write code for a web scraper") == TaskType.CODING


def test_route_task_reasoning():
    from rose.core.routing import route_task, TaskType
    assert route_task("analyze the feasibility of this design") == TaskType.REASONING


def test_route_task_simple():
    from rose.core.routing import route_task, TaskType
    assert route_task("what time is it") == TaskType.SIMPLE


def test_run_python_code_basic():
    from rose.tools.python_sandbox import run_python_code
    result = run_python_code.invoke({"code": "print('hello')"})
    assert result["success"] is True
    assert "hello" in result["stdout"]


def test_run_python_code_error():
    from rose.tools.python_sandbox import run_python_code
    result = run_python_code.invoke({"code": "raise ValueError('test error')"})
    assert result["success"] is False


def test_run_python_code_timeout():
    from rose.tools.python_sandbox import run_python_code
    result = run_python_code.invoke({"code": "import time; time.sleep(60)", "timeout": 2})
    assert result["success"] is False
    assert "timed out" in result.get("error", "").lower()
