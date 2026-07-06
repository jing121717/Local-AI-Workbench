@echo off
echo ========================================
echo  Local AI Workbench - Install Dependencies
echo ========================================
echo.

cd /d "%~dp0.."

echo [1/3] Checking Python...
python --version >nul 2>&1
if errorlevel 1 (
    echo ERROR: Python not found, please install Python 3.8+
    pause
    exit /b 1
)
echo Python OK
echo.

echo [2/3] Creating venv and installing backend...
if not exist ".venv" (
    python -m venv .venv
)
call .venv\Scripts\activate.bat
pip install -r requirements.txt
echo.

echo [3/3] Installing frontend dependencies...
cd frontend
call npm install
cd ..
echo.

echo [4/4] Copying env file...
if not exist ".env" (
    copy env.example .env
)
echo.

echo ========================================
echo  Done!
echo ========================================
echo.
echo Next steps:
echo   1. Open NEW terminal, cd to scripts folder
echo   2. Run: start_backend.bat
echo   3. Open ANOTHER terminal, cd to scripts folder
echo   4. Run: start_frontend.bat
echo.
pause
