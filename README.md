# ROSE AI Assistant

Jarvis-style V1 scaffold for a modular AI system with research, diagnostics, computer control, memory, and verification.

## Stack

- Python + FastAPI
- LangGraph orchestration
- PostgreSQL for structured state
- Qdrant for semantic memory
- Playwright for browser automation
- MCP for tool integration
- Docker Compose for local development

## Layout

```text
app/
  core/
  agents/
  tools/
  memory/
  research/
  security/
  ui/
infra/
tests/
```

## Start

```bash
docker compose up --build
```
