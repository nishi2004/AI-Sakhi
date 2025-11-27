@echo off
echo ========================================
echo AI Sakhi - Academic Assistant Setup
echo ========================================
echo.

echo [1/5] Checking Python installation...
python --version
if errorlevel 1 (
    echo ERROR: Python is not installed or not in PATH
    echo Please install Python 3.8 or higher from python.org
    pause
    exit /b 1
)
echo.

echo [2/5] Creating virtual environment...
if exist venv (
    echo Virtual environment already exists, skipping...
) else (
    python -m venv venv
    echo Virtual environment created successfully!
)
echo.

echo [3/5] Activating virtual environment...
call venv\Scripts\activate.bat
echo.

echo [4/5] Installing Python dependencies...
pip install --upgrade pip
pip install -r requirements.txt
echo.

echo [5/5] Setup complete!
echo.
echo ========================================
echo IMPORTANT: Additional Setup Required
echo ========================================
echo.
echo 1. Install Tesseract OCR for image text extraction:
echo    Download from: https://github.com/UB-Mannheim/tesseract/wiki
echo    Install to: C:\Program Files\Tesseract-OCR
echo.
echo 2. Install Ollama and download a model:
echo    Download from: https://ollama.ai
echo    After installation, run: ollama pull llama3.2:latest
echo.
echo ========================================
echo To start the application:
echo ========================================
echo 1. Start Ollama: ollama serve
echo 2. Run this script: run.bat
echo    OR manually: venv\Scripts\activate ^&^& python app.py
echo.
pause
