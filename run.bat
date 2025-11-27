@echo off
echo ========================================
echo Starting AI Sakhi - Academic Assistant
echo ========================================
echo.

echo Activating virtual environment...
call venv\Scripts\activate.bat
echo.

echo Checking if Ollama is running...
curl -s http://localhost:11434/api/tags >nul 2>&1
if errorlevel 1 (
    echo.
    echo WARNING: Ollama server is not running!
    echo Please start Ollama in another terminal: ollama serve
    echo.
    pause
)

echo Starting Flask application...
echo.
echo Application will be available at: http://localhost:5000
echo Press Ctrl+C to stop the server
echo.
python app.py
