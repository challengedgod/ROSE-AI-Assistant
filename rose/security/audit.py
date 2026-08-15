"""Action audit log for ROSE.

Records every tool invocation, its risk level, and whether it was
auto-approved, user-approved, or rejected. Backed by the AuditLog SQLAlchemy
model when a database session is available; falls back to an in-memory list
otherwise (useful for tests / offline runs).
"""

from dataclasses import dataclass, field
from datetime import datetime
from typing import Optional


@dataclass
class AuditEntry:
    session_id: Optional[str]
    action: str
    tool_name: Optional[str]
    risk_level: Optional[str]
    approved: str  # auto/user/rejected
    details: dict = field(default_factory=dict)
    timestamp: datetime = field(default_factory=datetime.utcnow)


class AuditLogger:
    """A minimal in-memory audit trail. Can be swapped for a DB-backed
    implementation using rose.memory.models.AuditLog in production."""

    def __init__(self):
        self._entries: list[AuditEntry] = []

    def record(
        self,
        action: str,
        tool_name: Optional[str] = None,
        risk_level: Optional[str] = None,
        approved: str = "auto",
        session_id: Optional[str] = None,
        details: Optional[dict] = None,
    ) -> AuditEntry:
        entry = AuditEntry(
            session_id=session_id,
            action=action,
            tool_name=tool_name,
            risk_level=risk_level,
            approved=approved,
            details=details or {},
        )
        self._entries.append(entry)
        return entry

    def history(self, session_id: Optional[str] = None) -> list[AuditEntry]:
        if session_id is None:
            return list(self._entries)
        return [e for e in self._entries if e.session_id == session_id]

    def clear(self):
        self._entries.clear()


audit_logger = AuditLogger()
