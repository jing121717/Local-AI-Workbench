# Local AI Workbench

An integrated full-stack local AI workbench project, including Web frontend, FastAPI backend service, and PySide6 desktop GUI client. The project is designed around local Qwen large language models, LangChain, Chroma, MySQL, Redis, and PDF knowledge base Q&A scenarios by default.

## Project Introduction

- Web Frontend: Built with Vue 3 + TypeScript + Element Plus + Pinia, supporting JWT login, SSE streaming conversations, multi-session management, and PDF knowledge base pages
- Backend: Layered implementation using FastAPI with authentication, RAG retrieval Q&A, rate limiting, session caching, knowledge base management, and global exception handling
- Desktop Client: Split-pane GUI built with PySide6, uses QThread to avoid blocking the interface during model inference and file parsing, supports offline mode and SQLite local cache
- Deployment: Includes Dockerfile, docker-compose.yml, requirements.txt, .gitignore, startup scripts, and PyInstaller packaging commands

## Technology Stack

- Frontend: Vue 3, TypeScript, Vite, Element Plus, Pinia, Axios
- Backend: FastAPI, SQLAlchemy, LangChain, Chroma, Redis, MySQL, JWT, PyPDF
- Models: Qwen open-source large language models, BGE Chinese embedding model
- Desktop: PySide6, QThread, SQLite, local cache
- Deployment: Docker Compose, PyInstaller

## Feature List

- JWT login authentication
- SSE streaming conversations
- Multi-session management
- PDF upload and knowledge base indexing
- LangChain + Chroma RAG retrieval Q&A
- Redis token bucket rate limiting and session cache reservation
- MySQL user and knowledge base record storage
- Global exception handling and CORS processing
- PySide6 desktop three-panel interface
- QThread multi-threaded processing for chat and PDF parsing
- SQLite local message and document cache
- Offline mode local document Q&A fallback

## Directory Structure

```text
local-ai-workbench/
├─ frontend/                # Vue3 Web frontend
├─ backend/                 # FastAPI backend
│  └─ app/
│     ├─ api/               # Routing layer
│     ├─ core/              # Configuration, exceptions, security, rate limiting
│     ├─ db/                # Database base class and sessions
│     ├─ models/            # ORM models
│     ├─ repositories/      # Repository layer
│     ├─ schemas/           # DTO / Pydantic
│     └─ services/          # Business layer / RAG / authentication
├─ gui/                     # PySide6 desktop client
├─ docs/
│  └─ screenshots/          # Screenshot storage directory
├─ Dockerfile
├─ docker-compose.yml
├─ requirements.txt
└─ scripts/
```

## Local Startup Steps

1. Create virtual environment and install dependencies

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
```

2. Prepare environment variables

```bash
copy env.example .env
```

3. Initialize the database

```bash
python backend/init_db.py
```

4. Start the backend

```bash
uvicorn backend.app.main:app --host 0.0.0.0 --port 8000 --reload
```

5. Start the frontend

```bash
cd frontend
npm install
npm run dev
```

6. Start the desktop client

```bash
python gui/main.py
```

Default admin account:

- Username: `admin`
- Password: `Admin@123456`

## Docker Deployment Tutorial

```bash
docker compose up --build
```

Service descriptions:

- Web Frontend: `http://localhost:5173`
- FastAPI: `http://localhost:8000`
- MySQL: `localhost:3306`
- Redis: `localhost:6379`

## Qwen and RAG Notes

- Default model name configured in `.env` as `Qwen/Qwen2.5-1.5B-Instruct`
- Default embedding model: `BAAI/bge-small-zh-v1.5`
- Models will be downloaded on first run, CPU mode works but is slower
- If the local model environment is not ready, the backend will automatically fallback to prompt mode while maintaining the same API structure

## PyInstaller Packaging Tutorial

```bash
pyinstaller --noconsole --onefile --name local-ai-workbench-gui gui/main.py
```

Or run directly:

```bash
bash scripts/package_gui.sh
```

## One-Click Startup Script

```bash
bash scripts/start_all.sh
```

## Screenshot Notes

- Place screenshots of the web and desktop clients in `docs/screenshots/`
- Directory is already reserved, you can directly add demo images

## Remarks

- Web and desktop clients share the same FastAPI API
- Desktop client in offline mode reads SQLite cached knowledge fragments to generate local answers
- To further integrate with enterprise-level Qwen inference, replace with higher-spec models or inference engines in `backend/app/services/rag_service.py`
