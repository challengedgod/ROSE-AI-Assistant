import pytest


def test_risk_levels_ordered():
    from rose.security.permissions import RiskLevel
    assert RiskLevel.ZERO < RiskLevel.LOW < RiskLevel.MEDIUM
    assert RiskLevel.MEDIUM < RiskLevel.ELEVATED < RiskLevel.HIGH
    assert RiskLevel.HIGH < RiskLevel.CRITICAL < RiskLevel.EXTREME


def test_tool_permissions_defined():
    from rose.security.permissions import TOOL_PERMISSIONS, RiskLevel
    assert "web_search" in TOOL_PERMISSIONS
    assert "delete_file" in TOOL_PERMISSIONS
    assert TOOL_PERMISSIONS["web_search"].risk_level == RiskLevel.ZERO
    assert TOOL_PERMISSIONS["delete_file"].risk_level == RiskLevel.CRITICAL
    assert TOOL_PERMISSIONS["delete_file"].requires_approval is True
    assert TOOL_PERMISSIONS["web_search"].requires_approval is False


def test_approval_request_format():
    from rose.security.permissions import PermissionManager
    pm = PermissionManager()
    req = pm.get_approval_request("delete_file")
    assert "tool" in req
    assert "risk_level" in req
    assert "reversible" in req
    assert "message" in req
