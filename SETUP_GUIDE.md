# Quick Setup Guide - AI Sakhi

## Step-by-Step Installation

### Step 1: Install Prerequisites

#### A. Install Python (if not already installed)
1. Download Python 3.8+ from: https://www.python.org/downloads/
2. During installation, **check "Add Python to PATH"**
3. Verify installation:
   ```bash
   python --version
   ```

#### B. Install Tesseract OCR
1. Download Windows installer: https://github.com/UB-Mannheim/tesseract/wiki
2. Run the installer
3. Install to default location: `C:\Program Files\Tesseract-OCR`
4. The setup script will handle the path configuration

#### C. Install Ollama
1. Download from: https://ollama.ai
2. Install the application
3. Open a terminal and pull a model:
   ```bash
   ollama pull llama3.2:latest
   ```
   
   **Alternative models:**
   - `ollama pull llama3.2:latest` (Recommended, ~2GB)
   - `ollama pull mistral:latest` (Alternative, ~4GB)
   - `ollama pull tinyllama:latest` (Lightweight, ~600MB)

### Step 2: Run Setup Script

1. Open Command Prompt or PowerShell
2. Navigate to the project folder:
   ```bash
   cd c:\Users\NISHI\OneDrive\Desktop\majorproject
   ```
3. Run the setup script:
   ```bash
   setup.bat
   ```

This will:
- Create a virtual environment
- Install all Python dependencies
- Verify installations

### Step 3: Configure Tesseract (if needed)

If Tesseract is installed in a different location, edit `app.py` and add after the imports:

```python
import pytesseract
pytesseract.pytesseract.tesseract_cmd = r'C:\Your\Custom\Path\tesseract.exe'
```

### Step 4: Start the Application

#### Option A: Using the run script (Recommended)
1. **First Terminal** - Start Ollama:
   ```bash
   ollama serve
   ```

2. **Second Terminal** - Run the app:
   ```bash
   run.bat
   ```

#### Option B: Manual start
1. **First Terminal** - Start Ollama:
   ```bash
   ollama serve
   ```

2. **Second Terminal** - Activate environment and run:
   ```bash
   venv\Scripts\activate
   python app.py
   ```

### Step 5: Access the Application

1. Open your web browser
2. Navigate to: **http://localhost:5000**
3. You should see the AI Sakhi interface!

## Testing the Features

### Test Academic Queries
1. Click on **"Academic Queries"** card
2. Ask: "Explain quantum computing in simple terms"
3. You should get a complete, detailed response

### Test Note Summarization

#### Test with Text:
1. Click on **"Summarize Notes"** card
2. Paste some text in the textarea
3. Click **"Summarize"**
4. Click **"📥 Download PDF"** to save

#### Test with Camera:
1. Click **"📷 Use Camera"**
2. Allow camera permissions
3. Show some text to the camera
4. Click **"📸 Capture"**
5. Wait for OCR processing

#### Test with File Upload:
1. Click **"📁 Upload File"**
2. Select a PDF or image file
3. Wait for processing
4. Download the summary as PDF

## Troubleshooting

### Issue: "Python is not recognized"
**Solution:** Reinstall Python and check "Add to PATH" during installation

### Issue: "Ollama connection failed"
**Solution:** 
```bash
# Start Ollama server
ollama serve

# In another terminal, verify it's running
ollama list
```

### Issue: "Tesseract not found"
**Solution:** 
1. Verify installation: Check if `C:\Program Files\Tesseract-OCR\tesseract.exe` exists
2. Add to `app.py` after imports:
   ```python
   import pytesseract
   pytesseract.pytesseract.tesseract_cmd = r'C:\Program Files\Tesseract-OCR\tesseract.exe'
   ```

### Issue: "Camera not working"
**Solution:**
- Use HTTPS or localhost (required for camera access)
- Check browser camera permissions
- Try a different browser (Chrome recommended)

### Issue: "Module not found" errors
**Solution:**
```bash
venv\Scripts\activate
pip install -r requirements.txt
```

### Issue: Responses are incomplete
**Solution:** Use a more capable model:
```bash
ollama pull llama3.2:latest
```

## Verify Installation Checklist

- [ ] Python 3.8+ installed
- [ ] Tesseract OCR installed
- [ ] Ollama installed
- [ ] Ollama model downloaded (`ollama list` shows your model)
- [ ] Virtual environment created
- [ ] Dependencies installed (`pip list` shows Flask, reportlab, etc.)
- [ ] Ollama server running (`ollama serve`)
- [ ] Flask app running (`python app.py`)
- [ ] Browser can access http://localhost:5000

## Quick Commands Reference

```bash
# Setup (one-time)
setup.bat

# Start Ollama (Terminal 1)
ollama serve

# Start App (Terminal 2)
run.bat

# Or manually
venv\Scripts\activate
python app.py

# Check Ollama models
ollama list

# Pull a new model
ollama pull llama3.2:latest

# Test Ollama
ollama run llama3.2:latest "Hello"
```

## System Requirements

- **OS:** Windows 10/11 (or Linux/macOS with modifications)
- **Python:** 3.8 or higher
- **RAM:** 8GB minimum (16GB recommended)
- **Storage:** 5GB for Ollama models
- **Browser:** Chrome, Firefox, or Edge (latest version)
- **Camera:** Optional, for note capture feature

## Next Steps

Once everything is running:

1. **Explore Academic Queries** - Ask complex questions
2. **Test Summarization** - Upload PDFs or capture notes
3. **Download PDFs** - Export your summaries
4. **Customize** - Modify prompts in `app.py` for your needs

## Need Help?

Check the main README.md for:
- Detailed feature documentation
- Advanced configuration options
- API customization
- Security notes

---

**Happy Learning with AI Sakhi! 🎓**
