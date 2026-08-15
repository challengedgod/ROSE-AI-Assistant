from langchain_core.tools import tool
from pathlib import Path
from typing import Optional, List
import os


ALLOWED_BASE_DIRS = ["/tmp/rose_workspace", os.path.expanduser("~/rose_workspace")]


def _is_safe_path(path: str) -> bool:
    resolved = Path(path).resolve()
    for base in ALLOWED_BASE_DIRS:
        base_path = Path(base).resolve()
        try:
            resolved.relative_to(base_path)
            return True
        except ValueError:
            continue
    return False


@tool
def read_file(path: str) -> dict:
    """Read contents of a file. Only works within allowed workspace directories."""
    if not _is_safe_path(path):
        return {"error": f"Path not in allowed directories: {path}"}
    try:
        content = Path(path).read_text(encoding="utf-8")
        return {"path": path, "content": content, "size": len(content)}
    except Exception as e:
        return {"path": path, "error": str(e)}


@tool
def write_file(path: str, content: str) -> dict:
    """Write content to a file. Only works within allowed workspace directories."""
    if not _is_safe_path(path):
        return {"error": f"Path not in allowed directories: {path}"}
    try:
        p = Path(path)
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(content, encoding="utf-8")
        return {"path": path, "success": True, "size": len(content)}
    except Exception as e:
        return {"path": path, "error": str(e)}


@tool
def list_directory(path: str) -> dict:
    """List contents of a directory."""
    if not _is_safe_path(path):
        return {"error": f"Path not in allowed directories: {path}"}
    try:
        p = Path(path)
        if not p.exists():
            return {"path": path, "error": "Directory does not exist"}
        entries = []
        for entry in p.iterdir():
            entries.append({
                "name": entry.name,
                "type": "directory" if entry.is_dir() else "file",
                "size": entry.stat().st_size if entry.is_file() else None,
            })
        return {"path": path, "entries": entries}
    except Exception as e:
        return {"path": path, "error": str(e)}


@tool
def delete_file(path: str) -> dict:
    """Delete a file. Requires explicit permission. Only works within allowed workspace directories."""
    if not _is_safe_path(path):
        return {"error": f"Path not in allowed directories: {path}"}
    try:
        p = Path(path)
        if not p.exists():
            return {"path": path, "error": "File does not exist"}
        p.unlink()
        return {"path": path, "deleted": True}
    except Exception as e:
        return {"path": path, "error": str(e)}
