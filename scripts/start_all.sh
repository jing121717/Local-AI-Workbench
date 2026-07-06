#!/usr/bin/env bash
set -e

ROOT_DIR="$(cd "$(dirname "$0")/.." && pwd)"
cd "$ROOT_DIR"

if [ ! -d ".venv" ]; then
  python -m venv .venv
fi

source .venv/bin/activate
pip install -r requirements.txt
python backend/init_db.py

cd "$ROOT_DIR/frontend"
npm install
npm run dev &

cd "$ROOT_DIR"
uvicorn backend.app.main:app --host 0.0.0.0 --port 8000 --reload
