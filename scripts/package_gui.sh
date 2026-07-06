#!/usr/bin/env bash
set -e
ROOT_DIR="$(cd "$(dirname "$0")/.." && pwd)"
cd "$ROOT_DIR"
pyinstaller --noconsole --onefile --name local-ai-workbench-gui gui/main.py
