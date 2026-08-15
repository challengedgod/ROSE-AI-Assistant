from enum import IntEnum
from typing import Optional
from dataclasses import dataclass


class RiskLevel(IntEnum):
    ZERO = 0    # Search web, read public info
    LOW = 1     # Read file, list directory
    MEDIUM = 2  # Create/write file
    ELEVATED = 3  # Modify software, install packages
    HIGH = 4    # Send message, post to web
    CRITICAL = 5  # Delete data, modify system
    EXTREME = 6   # Financial, legal, security action


@dataclass
class ToolPermission:
    name: str
    risk_level: RiskLevel
    requires_approval: bool
    reversible: bool
    description: str


TOOL_PERMISSIONS = {
    "web_search": ToolPermission("web_search", RiskLevel.ZERO, False, True, "Search the web"),
    "open_url": ToolPermission("open_url", RiskLevel.ZERO, False, True, "Open a URL"),
    "read_file": ToolPermission("read_file", RiskLevel.LOW, False, True, "Read a file"),
    "list_directory": ToolPermission("list_directory", RiskLevel.LOW, False, True, "List a directory"),
    "write_file": ToolPermission("write_file", RiskLevel.MEDIUM, False, True, "Write a file"),
    "create_file": ToolPermission("create_file", RiskLevel.MEDIUM, False, True, "Create a file"),
    "run_python": ToolPermission("run_python", RiskLevel.ELEVATED, True, True, "Execute Python code"),
    "run_shell": ToolPermission("run_shell", RiskLevel.ELEVATED, True, False, "Execute shell command"),
    "install_package": ToolPermission("install_package", RiskLevel.ELEVATED, True, True, "Install a package"),
    "browse_website": ToolPermission("browse_website", RiskLevel.LOW, False, True, "Browse a website"),
    "click_element": ToolPermission("click_element", RiskLevel.MEDIUM, False, True, "Click on web element"),
    "fill_form": ToolPermission("fill_form", RiskLevel.HIGH, True, True, "Fill out a web form"),
    "send_email": ToolPermission("send_email", RiskLevel.HIGH, True, False, "Send an email"),
    "delete_file": ToolPermission("delete_file", RiskLevel.CRITICAL, True, False, "Delete a file"),
    "modify_system": ToolPermission("modify_system", RiskLevel.CRITICAL, True, False, "Modify system settings"),
    "financial_action": ToolPermission("financial_action", RiskLevel.EXTREME, True, False, "Perform financial action"),
}


class PermissionManager:
    def __init__(self, auto_approve_level: RiskLevel = RiskLevel.LOW):
        self.auto_approve_level = auto_approve_level
        self._session_approvals: set[str] = set()

    def check_permission(self, tool_name: str) -> tuple[bool, Optional[str]]:
        """Returns (auto_approved, reason_if_blocked)"""
        perm = TOOL_PERMISSIONS.get(tool_name)
        if not perm:
            return False, f"Unknown tool: {tool_name}"

        if perm.risk_level <= self.auto_approve_level:
            return True, None

        if tool_name in self._session_approvals:
            return True, None

        return False, f"Tool '{tool_name}' requires approval (risk level: {perm.risk_level.name})"

    def approve(self, tool_name: str):
        self._session_approvals.add(tool_name)

    def get_approval_request(self, tool_name: str) -> dict:
        perm = TOOL_PERMISSIONS.get(tool_name, ToolPermission(tool_name, RiskLevel.EXTREME, True, False, "Unknown tool"))
        return {
            "tool": tool_name,
            "risk_level": perm.risk_level.name,
            "reversible": perm.reversible,
            "description": perm.description,
            "message": f"ROSE wants to: {perm.description}. Risk: {perm.risk_level.name}. Reversible: {perm.reversible}. Approve?",
        }
