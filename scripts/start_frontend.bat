@echo off
echo ========================================
echo  Local AI Workbench - Start Frontend
echo ========================================
echo.

cd /d "%~dp0..\frontend"

echo Starting frontend dev server...
echo Frontend at: http://localhost:5173
echo.
npm run dev
