# Agentic AI Platform

A portfolio implementation of a model-backed business assistant with specialist routing, deterministic numerical analytics and response review.

![CI](https://github.com/MAHESH-KMB/agentic-ai-platform/actions/workflows/ci.yml/badge.svg)

## Architecture

```mermaid
flowchart TD
    UI[React dashboard] --> API[FastAPI]
    API --> T[Optional numeric statistics]
    T --> R[LangGraph router]
    R --> A[Analytics specialist]
    R --> B[Research specialist]
    A --> V[Reviewer]
    B --> V
    V --> API
    A -. model calls .-> L[OpenAI]
    B -. model calls .-> L
    V -. model calls .-> L
    M[MCP stdio server] --> S[Shared Python statistics tool]
    T --> S
```

## Features

- Deterministic routing to research or analytics specialists.
- Model-generated drafts and reviewer responses.
- Real descriptive statistics on supplied numeric data.
- Client-managed conversation history (last ten messages).
- React dashboard, FastAPI endpoints and Docker Compose configuration.
- Standalone MCP server exposing the statistics tool.

## Technology stack

Python, FastAPI, LangGraph, OpenAI SDK, MCP SDK, React, TypeScript, Vite, NGINX, Docker and GitHub Actions.

## Quick start

Install Docker with Compose. Set your own OpenAI API key in the environment (never commit it).

```bash
export OPENAI_API_KEY="your-key"
docker compose up --build
```

Open http://localhost:8080. On PowerShell use `$env:OPENAI_API_KEY = "your-key"` instead of export.

## Local development

```bash
python -m pip install -r requirements.txt
python -m uvicorn app.main:app --reload
```

In another terminal:

```bash
cd frontend
npm install
npm run dev
```

Open the local URL printed by Vite. API documentation is available at http://localhost:8000/docs.

## Example request

```bash
curl -X POST http://localhost:8000/run -H 'Content-Type: application/json' -d '{"request":"Analyze these sales metrics","values":[10,20,30]}'
```

The deterministic statistics include count 3, sum 60 and mean 20. The generated explanation depends on the configured model.

## MCP server

Run `python -m app.mcp_server` from the repository root using an MCP-compatible stdio client. This server exposes numeric_summary; the web backend currently calls the shared Python tool directly.

## Testing

```bash
python -m pip install pytest httpx
python -m pytest -q
cd frontend
npm install
npm run build
```

The initial GitHub Actions run passed backend tests (mocked model calls) and the frontend build.

## Current limitations and roadmap

This is a portfolio prototype, not a production service. Live model calls, Docker deployment and MCP interoperability have not yet been verified. Research does not browse the web. Routing is rule-based, history is client-managed, and there is no authentication, persistent storage or production observability. Future work includes MCP client orchestration, evaluation datasets, access control and deployment validation.
