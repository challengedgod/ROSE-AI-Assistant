"""Working memory: LangGraph checkpointer backed by PostgreSQL (or an
in-memory fallback for local development/tests).

This lets a conversation's full agent state be persisted and resumed across
turns/process restarts.
"""

from typing import Optional


def get_checkpointer(database_url: Optional[str] = None):
    """Return a LangGraph checkpointer.

    Uses ``langgraph.checkpoint.postgres`` when a database URL is provided
    and the optional Postgres checkpoint dependency is installed; otherwise
    falls back to the in-memory checkpointer, which is sufficient for local
    development and tests.
    """
    from rose.core.config import settings

    url = database_url or settings.database_url

    try:
        from langgraph.checkpoint.postgres import PostgresSaver

        return PostgresSaver.from_conn_string(url)
    except Exception:
        from langgraph.checkpoint.memory import MemorySaver

        return MemorySaver()
