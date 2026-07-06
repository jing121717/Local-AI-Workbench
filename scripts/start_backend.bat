@echo off
echo ========================================
echo  Local AI Workbench - Start Backend
echo ========================================
echo.

cd /d "%~dp0.."

if not exist ".venv" (
    echo ERROR: .venv not found, run install_deps.bat first
    pause
    exit /b 1
)

if not exist ".env" (
    echo Copying env file...
    copy env.example .env
)

call .venv\Scripts\activate.bat

echo Initializing database...
python backend\init_db.py

echo.
echo Starting backend...
echo Backend at: http://localhost:8000
echo API docs: http://localhost:8000/docs
echo.
uvicorn backend.app.main:app --host 0.0.0.0 --port 8000 --reload
