"""Episodic memory: full record of past conversations/tasks ("episodes")
so ROSE can recall what it worked on and what the outcome was.
"""

from dataclasses import dataclass, field
from datetime import datetime
from typing import List, Optional


@dataclass
class Episode:
    task_id: str
    session_id: str
    objective: str
    outcome: Optional[str] = None
    status: str = "pending"
    confidence: Optional[float] = None
    sources: List[dict] = field(default_factory=list)
    created_at: datetime = field(default_factory=datetime.utcnow)
    completed_at: Optional[datetime] = None


class EpisodicMemory:
    """In-memory episode store, intended to be backed by the `Task` /
    `Conversation` SQLAlchemy models in production (see memory.models)."""

    def __init__(self):
        self._episodes: dict[str, Episode] = {}

    def start_episode(self, task_id: str, session_id: str, objective: str) -> Episode:
        episode = Episode(task_id=task_id, session_id=session_id, objective=objective, status="running")
        self._episodes[task_id] = episode
        return episode

    def complete_episode(self, task_id: str, outcome: str, confidence: Optional[float] = None) -> Optional[Episode]:
        episode = self._episodes.get(task_id)
        if episode is None:
            return None
        episode.outcome = outcome
        episode.status = "done"
        episode.confidence = confidence
        episode.completed_at = datetime.utcnow()
        return episode

    def get_episode(self, task_id: str) -> Optional[Episode]:
        return self._episodes.get(task_id)

    def episodes_for_session(self, session_id: str) -> List[Episode]:
        return [e for e in self._episodes.values() if e.session_id == session_id]

    def recent(self, limit: int = 10) -> List[Episode]:
        return sorted(self._episodes.values(), key=lambda e: e.created_at, reverse=True)[:limit]
