@echo off
echo ========================================
echo  Local AI Workbench - Cleanup
echo ========================================
echo.
echo This will delete: .venv, node_modules, .env, db files
echo Continue?
pause

cd ..

echo Removing .venv...
if exist ".venv" (
    rmdir /s /q ".venv"
)

echo Removing frontend\node_modules...
if exist "frontend\node_modules" (
    rmdir /s /q "frontend\node_modules"
)

echo Removing .env...
if exist ".env" (
    del /f /q ".env"
)

echo Removing db files...
del /f /q *.db 2>nul
del /f /q *.sqlite3 2>nul

echo Removing data dirs...
if exist "uploads" rmdir /s /q "uploads"
if exist "chroma" rmdir /s /q "chroma"
if exist "gui_cache" rmdir /s /q "gui_cache"
if exist "logs" rmdir /s /q "logs"

echo.
echo Done! Now safe to upload to GitHub.
pause
