# ROSE-AI-Assistant
Jarvis Like AI, Trial 1, Prototype 1

## ROSE — Reasoning & Operations Support Engine

ROSE is a JARVIS-like AI assistant built on [LangGraph](https://github.com/langchain-ai/langgraph). It routes
tasks between an executive planner and specialist agents (research, science, coding, computer control,
diagnostics, verification), uses a capability-based permission system for risky actions, and remembers
context across conversations via Postgres + Qdrant.

### Architecture

```
rose/
├── core/        # config, logging, persona, model routing, LangGraph state
├── agents/      # executive, research, science, coding, computer, diagnostic, verification
├── tools/       # web search, browser automation, filesystem, terminal, research APIs, python sandbox
├── memory/      # working (checkpointer), semantic (Qdrant), episodic, SQLAlchemy models
├── research/    # literature search, data analysis, citation management
├── security/    # permissions, sandboxing, audit log
├── voice/       # speech-to-text / text-to-speech
├── graph.py     # the compiled LangGraph graph
└── main.py      # FastAPI entry point (REST + WebSocket)

ui/              # Next.js chat frontend
tests/           # pytest test suite
```

### Quick start

```bash
cp .env.example .env   # set OPENAI_API_KEY and SECRET_KEY
pip install -r requirements.txt
pip install -e .
uvicorn rose.main:app --reload
```

Or run the full stack (Postgres, Redis, Qdrant, and the app) with Docker Compose:

```bash
docker compose up --build
```

### Running tests

```bash
pip install pytest pytest-asyncio
python -m pytest tests/ -v
```

### Safety

Every tool is classified by risk level (`rose/security/permissions.py`), from `ZERO` (web search) to
`EXTREME` (financial actions). Medium-to-high risk actions require explicit user approval before ROSE
executes them, and every action is recorded in an audit log.

