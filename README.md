# AI Sakhi - Advanced Academic Assistant

A comprehensive academic assistant powered by Ollama LLM with enhanced features for complete responses, note summarization, OCR support, and PDF export.

## Features

### 🎓 Academic Queries
- **Complete, full-length responses** - No truncation or early cutoff
- Enhanced prompting for thorough academic answers
- Includes explanations, examples, and definitions
- Optimized for academic and technical questions

### 📝 Notes Summarizer
- **Multiple input methods:**
  - 📁 Upload PDF files
  - 📷 Capture handwritten/printed notes with camera
  - 🖼️ Upload image files (JPG, PNG, etc.)
  - ⌨️ Type or paste text directly
  
- **OCR Support** - Extract text from images and handwritten notes
- **Paragraph format summaries** - Clean, flowing paragraphs (not bullet points)
- **PDF Export** - Download any summary as a formatted PDF document

### 🎨 User Interface
- Modern, responsive sidebar design
- Fullscreen chat modals for focused interaction
- Real-time camera preview for note capture
- File upload with drag-and-drop support
- One-click PDF download

## Prerequisites

### 1. Ollama Installation
Install Ollama and download a model:
```bash
# Install Ollama from https://ollama.ai
# Pull a model (e.g., llama3.2)
ollama pull llama3.2:latest
```

### 2. Tesseract OCR (for image text extraction)
**Windows:**
- Download installer from: https://github.com/UB-Mannheim/tesseract/wiki
- Install to default location: `C:\Program Files\Tesseract-OCR`
- Add to PATH or set in code

**Linux:**
```bash
sudo apt-get install tesseract-ocr
```

**macOS:**
```bash
brew install tesseract
```

## Installation

### 1. Clone or navigate to the project directory
```bash
cd c:\Users\NISHI\OneDrive\Desktop\majorproject
```

### 2. Create a virtual environment (recommended)
```bash
python -m venv venv
venv\Scripts\activate  # Windows
# source venv/bin/activate  # Linux/macOS
```

### 3. Install Python dependencies
```bash
pip install -r requirements.txt
```

### 4. Configure Tesseract path (if needed)
If Tesseract is not in your PATH, add this to `app.py`:
```python
import pytesseract
pytesseract.pytesseract.tesseract_cmd = r'C:\Program Files\Tesseract-OCR\tesseract.exe'
```

## Usage

### 1. Start Ollama server
```bash
ollama serve
```

### 2. Run the Flask application
```bash
python app.py
```

### 3. Open your browser
Navigate to: `http://localhost:5000`

## How to Use

### Academic Queries
1. Click on **"Academic Queries"** card
2. Type your question in the input field
3. Press Enter or click **Send**
4. Receive complete, well-structured answers

### Summarize Notes

#### Option 1: Upload a File
1. Click on **"Summarize Notes"** card
2. Click **"📁 Upload File"**
3. Select a PDF or image file
4. Wait for processing and summarization
5. Click **"📥 Download PDF"** to save the summary

#### Option 2: Use Camera
1. Click on **"Summarize Notes"** card
2. Click **"📷 Use Camera"**
3. Allow camera permissions
4. Position your notes in view
5. Click **"📸 Capture"**
6. Wait for OCR processing and summarization
7. Download as PDF if needed

#### Option 3: Type/Paste Text
1. Click on **"Summarize Notes"** card
2. Type or paste your notes in the text area
3. Click **"Summarize"**
4. Download the summary as PDF

## Configuration

### Ollama Model
Change the model in `app.py`:
```python
def query_ollama(prompt, model=os.getenv("OLLAMA_MODEL", "llama3.2:latest"), max_tokens=2048):
```

Or set environment variable:
```bash
set OLLAMA_MODEL=llama3.2:latest  # Windows
export OLLAMA_MODEL=llama3.2:latest  # Linux/macOS
```

### Response Length
Adjust `max_tokens` parameter in `app.py`:
- Academic queries: `max_tokens=3000`
- Summaries: `max_tokens=2500`

### Temperature Settings
Modify in `query_ollama()` function:
```python
"temperature": 0.7,  # 0.0 = deterministic, 1.0 = creative
```

## File Structure

```
majorproject/
├── app.py                 # Main Flask application
├── summarize_notes.py     # Summarization utilities
├── test.py               # Testing script
├── requirements.txt      # Python dependencies
├── README.md            # This file
└── templates/
    └── ui.html          # Frontend interface
```

## Troubleshooting

### Issue: "Camera access denied"
- **Solution:** Enable camera permissions in browser settings
- Chrome: Settings → Privacy and security → Site settings → Camera

### Issue: "OCR Error" or no text extracted
- **Solution:** 
  - Ensure Tesseract is installed correctly
  - Check image quality and text clarity
  - Verify Tesseract path in `app.py`

### Issue: "Error: Could not reach the server"
- **Solution:**
  - Ensure Ollama is running: `ollama serve`
  - Check if model is downloaded: `ollama list`
  - Verify Flask app is running on port 5000

### Issue: PDF download not working
- **Solution:**
  - Check browser download settings
  - Ensure popup blocker is disabled
  - Verify reportlab is installed: `pip install reportlab`

### Issue: Incomplete responses
- **Solution:**
  - Increase `max_tokens` in `query_ollama()` function
  - Use a more capable model (e.g., llama3.2 instead of tinyllama)
  - Check Ollama server logs for errors

## Dependencies

- **Flask** - Web framework
- **requests** - HTTP library for Ollama API
- **PyMuPDF (fitz)** - PDF text extraction
- **reportlab** - PDF generation
- **Pillow (PIL)** - Image processing
- **pytesseract** - OCR engine wrapper

## System Requirements

- **Python:** 3.8 or higher
- **RAM:** 8GB minimum (16GB recommended for larger models)
- **Storage:** 5GB for Ollama models
- **Browser:** Modern browser with camera support (Chrome, Firefox, Edge)

## Advanced Features

### Custom Prompts
Modify prompts in `app.py` for different summarization styles:
```python
summary_prompt = f"""Your custom prompt here..."""
```

### PDF Styling
Customize PDF appearance in `generate_pdf()` function:
- Font sizes
- Colors
- Margins
- Page layout

### Multi-language Support
Tesseract supports 100+ languages. Configure in `extract_text_from_image()`:
```python
text = pytesseract.image_to_string(img, lang='eng+fra')  # English + French
```

## Security Notes

- This application runs locally and does not send data to external servers (except Ollama)
- Camera access is only used for capturing notes
- Uploaded files are processed locally and can be deleted after use

## Contributing

Feel free to enhance this project by:
- Adding more input formats
- Improving OCR accuracy
- Enhancing UI/UX
- Adding more export formats

## License

This project is for educational purposes.

## Support

For issues or questions:
1. Check the Troubleshooting section
2. Verify all dependencies are installed
3. Ensure Ollama is running with the correct model

---

**Built with ❤️ for academic excellence**
