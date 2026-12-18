@echo off
setlocal
cd /d "%~dp0"

echo ============================================
echo   Starting Smart Water AI
echo ============================================

if exist ".venv\Scripts\activate.bat" (
    echo Activating virtual environment...
    call ".venv\Scripts\activate.bat"
) else (
    echo [Warning] .venv not found. Using system Python.
)

python -c "import fastapi" 2>nul
if errorlevel 1 (
    echo Installing dependencies from requirement.txt...
    python -m pip install -r requirement.txt
)

echo Opening frontend in default browser...
start "" "%~dp0frontend\index.html"

echo Starting FastAPI backend on http://127.0.0.1:8000 ...
echo Press Ctrl+C to stop the server.
python -m uvicorn backend.api:app --host 127.0.0.1 --port 8000 --reload

endlocal
