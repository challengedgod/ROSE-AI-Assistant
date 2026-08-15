"""Sandboxed terminal / shell execution tool for ROSE's Computer/Coding agents.

This is intentionally separate from python_sandbox.py: it runs arbitrary
shell commands (higher risk than plain Python) and is gated behind the
security.permissions system (risk level ELEVATED, requires_approval=True).
"""

from langchain_core.tools import tool
import subprocess
import shlex


# Commands that are explicitly blocked regardless of approval, since they
# are almost never legitimate for an assistant to run unsupervised.
BLOCKED_COMMANDS = {"rm", "mkfs", "dd", "shutdown", "reboot", "sudo", "su"}


@tool
def run_shell(command: str, timeout: int = 30, cwd: str = "/tmp/rose_workspace") -> dict:
    """Execute a shell command in a sandboxed subprocess and return stdout/stderr.

    This tool requires explicit user approval (ELEVATED risk, irreversible)
    and blocks a denylist of destructive commands outright.
    """
    try:
        tokens = shlex.split(command)
    except ValueError as e:
        return {"error": f"Could not parse command: {e}", "success": False}

    if not tokens:
        return {"error": "Empty command", "success": False}

    if tokens[0] in BLOCKED_COMMANDS:
        return {"error": f"Command '{tokens[0]}' is blocked for safety", "success": False}

    try:
        result = subprocess.run(
            tokens,
            capture_output=True,
            text=True,
            timeout=timeout,
            cwd=cwd,
        )
        return {
            "stdout": result.stdout[:5000] if result.stdout else "",
            "stderr": result.stderr[:2000] if result.stderr else "",
            "returncode": result.returncode,
            "success": result.returncode == 0,
        }
    except subprocess.TimeoutExpired:
        return {"error": f"Command timed out after {timeout} seconds", "success": False}
    except FileNotFoundError:
        return {"error": f"Command not found: {tokens[0]}", "success": False}
    except Exception as e:
        return {"error": str(e), "success": False}
