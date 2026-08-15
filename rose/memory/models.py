from sqlalchemy import Column, String, DateTime, JSON, Float, Text, Integer, ForeignKey
from sqlalchemy.orm import declarative_base
from sqlalchemy.sql import func

Base = declarative_base()


class Conversation(Base):
    __tablename__ = "conversations"

    id = Column(String, primary_key=True)
    session_id = Column(String, nullable=False, index=True)
    created_at = Column(DateTime, server_default=func.now())
    updated_at = Column(DateTime, server_default=func.now(), onupdate=func.now())
    metadata_ = Column("metadata", JSON, default=dict)


class Message(Base):
    __tablename__ = "messages"

    id = Column(String, primary_key=True)
    conversation_id = Column(String, ForeignKey("conversations.id"), nullable=False, index=True)
    role = Column(String, nullable=False)  # user/assistant/tool
    content = Column(Text, nullable=False)
    created_at = Column(DateTime, server_default=func.now())
    metadata_ = Column("metadata", JSON, default=dict)


class Task(Base):
    __tablename__ = "tasks"

    id = Column(String, primary_key=True)
    session_id = Column(String, nullable=False, index=True)
    objective = Column(Text, nullable=False)
    status = Column(String, nullable=False, default="pending")
    plan = Column(Text)
    result = Column(Text)
    confidence = Column(Float)
    created_at = Column(DateTime, server_default=func.now())
    completed_at = Column(DateTime)
    metadata_ = Column("metadata", JSON, default=dict)


class MemoryEntry(Base):
    __tablename__ = "memory_entries"

    id = Column(String, primary_key=True)
    memory_type = Column(String, nullable=False)  # personal/project/knowledge/episodic
    content = Column(Text, nullable=False)
    source = Column(String)
    confidence = Column(Float, default=1.0)
    created_at = Column(DateTime, server_default=func.now())
    last_confirmed = Column(DateTime)
    metadata_ = Column("metadata", JSON, default=dict)


class ResearchSource(Base):
    __tablename__ = "research_sources"

    id = Column(String, primary_key=True)
    task_id = Column(String, ForeignKey("tasks.id"), nullable=True, index=True)
    title = Column(Text)
    url = Column(Text)
    source_type = Column(String)  # web/arxiv/paper/dataset
    content_summary = Column(Text)
    confidence = Column(Float, default=1.0)
    created_at = Column(DateTime, server_default=func.now())
    metadata_ = Column("metadata", JSON, default=dict)


class AuditLog(Base):
    __tablename__ = "audit_logs"

    id = Column(Integer, primary_key=True, autoincrement=True)
    session_id = Column(String, index=True)
    action = Column(String, nullable=False)
    tool_name = Column(String)
    risk_level = Column(String)
    approved = Column(String)  # auto/user/rejected
    details = Column(JSON, default=dict)
    created_at = Column(DateTime, server_default=func.now())
