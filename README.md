# Multilingual AI Blog Generator  #for preview press ctrl + shift + v

A graph-based agentic AI workflow that generates blog titles and Markdown content from a user-provided topic and optionally translates the result into Hindi or French. Built with Python, FastAPI, LangGraph, LangChain and Groq.

## Problem statement

Writing and translating blog posts manually takes time. This project automates draft creation and multilingual translation through a modular, stateful LLM workflow exposed through a REST API.

## Features

- Topic-based, SEO-oriented title generation
- Detailed Markdown blog content generation
- English output by default; optional Hindi and French translation
- Conditional routing using LangGraph
- FastAPI REST endpoint and interactive Swagger documentation
- LangGraph Studio configuration and optional LangSmith tracing

## Technology stack

| Technology | Purpose |
|---|---|
| Python 3.12 | Application development |
| FastAPI / Uvicorn | REST API and ASGI server |
| LangGraph | Stateful workflow orchestration |
| LangChain / ChatGroq | LLM integration |
| Groq / openai/gpt-oss-20b | Generation and translation |
| TypedDict | Workflow state |
| uv | Dependency management |
| LangGraph Studio / LangSmith | Workflow inspection and tracing |

## Architecture

```mermaid
flowchart TD
    A[Client] --> B[FastAPI POST /blogs]
    B --> C{Language provided?}
    C -->|No| D[Topic graph: title creation]
    D --> E[Content generation]
    E --> J[JSON response]
    C -->|Hindi or French| F[Language graph: title creation]
    F --> G[Content generation]
    G --> H{Route}
    H -->|Hindi| I[Hindi translation]
    H -->|French| K[French translation]
    I --> J
    K --> J
```

The topic graph runs two LLM calls. The language graph runs four: title generation, content generation, title translation and content translation. Both graphs share the BlogState schema. Routing is deterministic and based on the requested language, rather than autonomous LLM tool selection.

## Project structure

```text
BLOG_AGENTIC_AI/
├── app.py
├── langgraph.json
├── pyproject.toml
├── uv.lock
├── requirements.txt
├── request.json
├── .python-version
├── .env.example
├── .gitignore
├── README.md
└── src/
    ├── graphs/
    │   └── graph_builder.py
    ├── llms/
    │   └── groq_llm.py
    ├── nodes/
    │   └── blog_node.py
    └── states/
        └── blogstate.py
```

## Local setup

Prerequisites: Python 3.12, uv and a Groq API key. LangSmith credentials are optional after removing the legacy mandatory key assignment in app.py.

From the project root in PowerShell:

```powershell
uv sync
Copy-Item .env.example .env
```

Edit `.env` with your own credentials. The uploaded baseline reads `GROQ_API_KEY` and assigns `LANGCHAIN_API_KEY` to `LANGSMITH_API_KEY` in app.py; either retain a valid legacy key locally or remove that assignment and use the standard LangSmith variables in the template. Do not commit `.env`.

Start the API:

```powershell
uv run uvicorn app:app --reload
```

Open http://127.0.0.1:8000/docs for interactive API documentation.

## API usage

`POST http://127.0.0.1:8000/blogs`

Content-Type: application/json

English (omit language in the baseline implementation):

```json
{"topic":"Agentic AI"}
```

Hindi:

```json
{"topic":"Artificial Intelligence","language":"hindi"}
```

French:

```json
{"topic":"Ethical AI","language":"french"}
```

Illustrative response shape (not a captured model output):

```json
{
  "data": {
    "topic": "Agentic AI",
    "blog": {
      "title": "Understanding Agentic AI",
      "content": "## Introduction\nGenerated blog content..."
    }
  }
}
```

Translation responses also include `current_language` in the graph state. Generated text varies by request.

## Workflow inspection

```powershell
uv run langgraph dev
```

Open the Studio URL printed in the terminal. The exported graph is the translation workflow. Example Studio input:

```json
{"topic":"Ethical AI","current_language":"french"}
```

## Testing and screenshots

Before publishing, verify English, Hindi and French requests in Postman or Swagger. Add actual screenshots of successful API responses and the Studio graph to a `docs/images/` directory, then embed them here. Do not include credentials in screenshots.

## Current limitations and planned improvements

- Baseline API does not validate empty topics or unsupported languages; add a Pydantic request model and error handling.
- Explicit `english` is not supported by baseline routing; omit language until validation/routing is updated.
- Baseline API uses synchronous graph execution inside an async endpoint.
- LLM-generated content may contain inaccuracies or incomplete translations; human review is recommended.
- No web research, citation verification, persistence, frontend or deployment is implemented in the reviewed source.
- Planned improvements: automated tests, a Streamlit UI, optional quality review node and deployment.

## Author

Prapti Thombre
