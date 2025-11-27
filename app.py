from flask import Flask, request, jsonify, render_template, send_file, Response, stream_with_context
from summarize_notes import summarize_pdf  # From your backend summarization script
import requests
import json
import fitz
import os
from io import BytesIO
from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
from reportlab.lib.units import inch
from PIL import Image
import pytesseract
from datetime import datetime
import hashlib
import threading
from concurrent.futures import ThreadPoolExecutor
from functools import lru_cache
import time
from queue import Queue
import gzip
import pickle

# Configure Tesseract path for Windows (update if installed elsewhere)
# Uncomment and modify if Tesseract is not in PATH
# pytesseract.pytesseract.tesseract_cmd = r'C:\Program Files\Tesseract-OCR\tesseract.exe'

app = Flask(__name__)

# Warm-up guard
_warmed_up = False

# === Performance Optimization Components ===

# Cache for query responses (in-memory)
query_cache = {}
CACHE_MAX_SIZE = 100
CACHE_EXPIRY = 3600  # 1 hour

# Thread pool for parallel processing
executor = ThreadPoolExecutor(max_workers=4)

# Background task tracking
background_tasks = {}
task_lock = threading.Lock()

# === Helper Functions for Caching ===
def get_cache_key(text):
    """Generate a hash key for caching"""
    return hashlib.md5(text.encode()).hexdigest()

def get_from_cache(key):
    """Retrieve from cache if exists and not expired"""
    if key in query_cache:
        cached_data, timestamp = query_cache[key]
        if time.time() - timestamp < CACHE_EXPIRY:
            return cached_data
        else:
            del query_cache[key]
    return None

def save_to_cache(key, data):
    """Save to cache with size limit"""
    if len(query_cache) >= CACHE_MAX_SIZE:
        # Remove oldest entry
        oldest_key = min(query_cache.keys(), key=lambda k: query_cache[k][1])
        del query_cache[oldest_key]
    query_cache[key] = (data, time.time())

# === Ollama Query Function (Enhanced for Complete Responses) ===
def query_ollama(prompt, model=os.getenv("OLLAMA_MODEL", "llama3:latest"), max_tokens=2048, use_cache=True, timeout=60):
    """
    Query Ollama API with enhanced parameters to ensure complete, full-length responses.
    Includes caching for repeated queries.
    """
    # Check cache first
    if use_cache:
        cache_key = get_cache_key(prompt)
        cached_result = get_from_cache(cache_key)
        if cached_result:
            return cached_result
    
    model_params = {
        "temperature": 0.2,
        "top_p": 0.5,
        "num_predict": max_tokens,
        "repeat_penalty": 1.3,
        "stop": [],
        "num_ctx": 256,  # Reduced for faster processing
    }

    OLLAMA_API_URL = "http://localhost:11434/api/generate"
    payload = {
        "model": model,
        "prompt": prompt,
        "stream": False,
        "options": {
            "temperature": model_params["temperature"],
            "top_p": model_params["top_p"],
            "num_predict": model_params["num_predict"],
            "repeat_penalty": model_params["repeat_penalty"],
            "num_ctx": model_params["num_ctx"],
        },
        "keep_alive": "15m",
    }

    try:
        # Use configurable timeout
        response = requests.post(url, json=payload, stream=False, timeout=timeout)
        if response.status_code == 200:
            result = response.json()
            answer = result.get("response", "")
            
            # Cache the result
            if use_cache:
                save_to_cache(cache_key, answer)
            
            return answer
        else:
            raise Exception(f"Error {response.status_code}: {response.text}")
    except requests.exceptions.Timeout:
        # Fallback response for timeout
        return "The AI service took too long to respond. Your content might be too large. Try uploading a smaller file or breaking it into sections."
    except requests.exceptions.ConnectionError:
        return "Cannot connect to AI service. Please ensure Ollama is running (ollama serve)."
    except Exception as e:
        raise Exception(f"AI Service Error: {str(e)}")

# === Streaming Ollama Query for Real-time Responses ===
def query_ollama_stream(prompt, model=os.getenv("OLLAMA_MODEL", "llama3:latest"), max_tokens=2048):
    """
    Query Ollama API with streaming for progressive response display
    """
    url = "http://localhost:11434/api/generate"
    payload = {
        "model": model,
        "prompt": prompt,
        "stream": True,
        "options": {
            "temperature": 0.7,
            "top_p": 0.9,
            "num_predict": max_tokens,
            "repeat_penalty": 1.1,
        },
        "keep_alive": "15m",
    }

    response = requests.post(url, json=payload, stream=True, timeout=60)
    if response.status_code == 200:
        for line in response.iter_lines():
            if line:
                try:
                    chunk = json.loads(line)
                    if "response" in chunk:
                        yield chunk["response"]
                except json.JSONDecodeError:
                    continue
    else:
        raise Exception(f"Error {response.status_code}: {response.text}")

# === Flask Routes ===
@app.route('/')
def home():
    return render_template('ui.html')  # Ensure ui.html is inside templates/

@app.route('/dashboard')
def dashboard():
    return render_template('dashboard.html')  # Time management dashboard

@app.before_request
def _warmup_once():
    global _warmed_up
    if _warmed_up:
        return
    try:
        query_ollama("say ready")
    except Exception:
        pass
    _warmed_up = True

# === Helper Function: Extract Text from Image using OCR (Optimized) ===
def extract_text_from_image(image_file):
    """Extract text from image using Tesseract OCR with preprocessing"""
    try:
        img = Image.open(image_file)
        
        # Optimize image for OCR
        # Convert to grayscale for better OCR performance
        img = img.convert('L')
        
        # Resize if too large (speeds up OCR)
        max_dimension = 2000
        if max(img.size) > max_dimension:
            ratio = max_dimension / max(img.size)
            new_size = tuple(int(dim * ratio) for dim in img.size)
            img = img.resize(new_size, Image.LANCZOS)
        
        text = pytesseract.image_to_string(img)
        return text.strip()
    except Exception as e:
        raise Exception(f"OCR Error: {str(e)}")

# === Helper Function: Chunk Large Text ===
def chunk_text(text, max_chunk_size=8000):
    """
    Split large text into smaller chunks to prevent timeout
    Tries to split at paragraph boundaries
    """
    if len(text) <= max_chunk_size:
        return [text]
    
    chunks = []
    paragraphs = text.split('\n\n')
    current_chunk = ""
    
    for para in paragraphs:
        if len(current_chunk) + len(para) + 2 <= max_chunk_size:
            current_chunk += para + "\n\n"
        else:
            if current_chunk:
                chunks.append(current_chunk.strip())
            current_chunk = para + "\n\n"
    
    if current_chunk:
        chunks.append(current_chunk.strip())
    
    return chunks

# === Helper Function: Summarize with Chunking ===
def summarize_with_chunking(text, max_chunk_size=4000):
    """
    Summarize large text by chunking it and summarizing each chunk,
    then combining the summaries. Optimized for speed.
    """
    # If text is small enough, summarize directly
    if len(text) <= max_chunk_size:
        prompt = f"""Summarize this text in 2 paragraphs:

{text}

Summary:"""
        try:
            return query_ollama(prompt, max_tokens=600, use_cache=False, timeout=120)
        except Exception as e:
            return f"Summary: {text[:500]}...\n\n[Note: Full summarization unavailable. Showing excerpt.]"
    
    # Split into chunks
    chunks = chunk_text(text, max_chunk_size)
    print(f"[Chunking] Split text into {len(chunks)} chunks")
    
    # Limit number of chunks to prevent excessive processing
    if len(chunks) > 8:
        print(f"[Chunking] Too many chunks ({len(chunks)}), limiting to first 8")
        chunks = chunks[:8]
    
    # Summarize each chunk
    chunk_summaries = []
    for i, chunk in enumerate(chunks):
        print(f"[Chunking] Processing chunk {i+1}/{len(chunks)}...")
        prompt = f"""Summarize briefly:

{chunk}

Summary:"""
        try:
            summary = query_ollama(prompt, max_tokens=300, use_cache=False, timeout=90)
            chunk_summaries.append(summary)
        except Exception as e:
            print(f"[Chunking] Chunk {i+1} failed: {str(e)}")
            # Add a fallback summary for failed chunks
            chunk_summaries.append(f"[Section {i+1}]: {chunk[:200]}...")
    
    # Combine all chunk summaries
    combined = "\n\n".join(chunk_summaries)
    
    # If combined summaries are still large, do a final summarization
    if len(combined) > 3000:
        print("[Chunking] Creating final combined summary...")
        final_prompt = f"""Combine into one summary (2-3 paragraphs):

{combined}

Summary:"""
        try:
            return query_ollama(final_prompt, max_tokens=600, use_cache=False, timeout=120)
        except Exception as e:
            print(f"[Chunking] Final summary failed: {str(e)}")
            return combined[:2000] + "\n\n[Note: Summary truncated due to length]"
    
    return combined

# === Helper Function: Generate PDF from Text ===
def generate_pdf(text, title="Summary"):
    """Generate a PDF file from text content"""
    from xml.sax.saxutils import escape
    
    buffer = BytesIO()
    doc = SimpleDocTemplate(buffer, pagesize=letter, rightMargin=72, leftMargin=72, topMargin=72, bottomMargin=18)
    
    # Container for the 'Flowable' objects
    elements = []
    
    # Define styles
    styles = getSampleStyleSheet()
    title_style = ParagraphStyle(
        'CustomTitle',
        parent=styles['Heading1'],
        fontSize=16,
        textColor='#4a90e2',
        spaceAfter=30,
        alignment=1  # Center alignment
    )
    
    body_style = ParagraphStyle(
        'CustomBody',
        parent=styles['BodyText'],
        fontSize=11,
        leading=16,
        alignment=4,  # Justify
        spaceAfter=12
    )
    
    # Add title - escape XML entities
    safe_title = escape(title)
    elements.append(Paragraph(safe_title, title_style))
    elements.append(Spacer(1, 0.2*inch))
    
    # Add timestamp
    timestamp = datetime.now().strftime("%B %d, %Y at %I:%M %p")
    elements.append(Paragraph(f"<i>Generated on {timestamp}</i>", styles['Normal']))
    elements.append(Spacer(1, 0.3*inch))
    
    # Add content - split into paragraphs and handle both \n\n and \n
    # First try double newlines, if not enough content, use single newlines
    paragraphs = text.split('\n\n')
    if len(paragraphs) < 3:  # If very few paragraphs, split by single newline
        paragraphs = text.split('\n')
    
    print(f"[PDF] Processing {len(paragraphs)} paragraphs")
    
    for i, para in enumerate(paragraphs):
        if para.strip():
            # Clean and format the text - escape XML entities
            clean_para = para.strip()
            # Keep line breaks for bullet points and numbered lists
            if clean_para.startswith(('•', '-', '*', '1.', '2.', '3.', '4.', '5.')):
                clean_para = clean_para  # Keep as is for lists
            else:
                clean_para = clean_para.replace('\n', ' ')  # Replace newlines with spaces for paragraphs
            
            safe_para = escape(clean_para)
            try:
                elements.append(Paragraph(safe_para, body_style))
                elements.append(Spacer(1, 0.1*inch))
                print(f"[PDF] Added paragraph {i+1}: {clean_para[:50]}...")
            except Exception as e:
                # If paragraph fails, skip it and log
                print(f"[PDF] Skipping problematic paragraph {i+1}: {str(e)[:100]}")
                continue
    
    # Build PDF
    doc.build(elements)
    buffer.seek(0)
    return buffer

# === Helper Function: Validate Academic Question ===
def is_academic_question(question):
    """
    Validate if a question is academic/educational in nature.
    Uses fast keyword-based pre-filtering before LLM validation.
    Returns (is_valid, reason) tuple.
    """
    question_lower = question.lower()
    
    # Fast keyword-based rejection for obvious non-academic questions
    non_academic_keywords = [
        'weather', 'temperature', 'forecast', 'rain', 'sunny', 'cloudy',
        'time now', 'current time', 'what time', 'date today',
        'news', 'latest news', 'breaking news',
        'movie', 'film', 'watch', 'netflix',
        'game', 'play', 'gaming',
        'restaurant', 'food near', 'eat',
        'shop', 'buy', 'purchase', 'price',
        'stock market', 'crypto', 'bitcoin',
        'sports score', 'match result', 'who won'
    ]
    
    # Check for obvious non-academic keywords
    for keyword in non_academic_keywords:
        if keyword in question_lower:
            return False, "I can only answer academic and educational questions. Please ask questions related to subjects like science, mathematics, history, literature, or other educational topics."
    
    # If no obvious non-academic keywords, allow the question (skip LLM validation for speed)
    # Most academic questions will pass through quickly
    return True, None

# === Academic Queries Route (Enhanced with Caching & Streaming) ===
@app.route('/ask', methods=['POST'])
def ask():
    data = request.get_json()
    question = data.get('question', '')
    stream = data.get('stream', False)
    
    if not question:
        return jsonify({"answer": "Please enter a question!"})
    
    # Validate if question is academic/educational
    is_valid, rejection_message = is_academic_question(question)
    if not is_valid:
        return jsonify({"answer": rejection_message})
    
    try:
        # Optimized prompt for quality answers with good speed
        enhanced_prompt = f"""Answer this academic question clearly and completely:

Question: {question}

Provide:
1. Main explanation (2-3 paragraphs)
2. Key points or examples
3. Brief conclusion

Answer:"""
        
        # Check if streaming is requested
        if stream:
            def generate():
                full_response = ""
                for chunk in query_ollama_stream(enhanced_prompt, max_tokens=700):
                    full_response += chunk
                    yield f"data: {json.dumps({'chunk': chunk})}\n\n"
                # Cache the complete response
                cache_key = get_cache_key(enhanced_prompt)
                save_to_cache(cache_key, full_response)
                yield f"data: {json.dumps({'done': True})}\n\n"
            
            return Response(stream_with_context(generate()), mimetype='text/event-stream')
        else:
            # Regular response with caching - reduced tokens for speed
            answer = query_ollama(enhanced_prompt, max_tokens=400, use_cache=True)
            return jsonify({"answer": answer, "cached": get_cache_key(enhanced_prompt) in query_cache})
    
    except Exception as e:
        return jsonify({"answer": f"Error: {str(e)}"})

# === Background Task Processing ===
def process_summarization_task(task_id, notes_text, use_cache=True):
    """Background task for summarization with chunking support"""
    try:
        with task_lock:
            background_tasks[task_id]['status'] = 'processing'
            background_tasks[task_id]['progress'] = 10
        
        # Use chunking strategy for large texts
        with task_lock:
            background_tasks[task_id]['progress'] = 30
        
        summary = summarize_with_chunking(notes_text, max_chunk_size=4000)
        
        with task_lock:
            background_tasks[task_id]['status'] = 'completed'
            background_tasks[task_id]['result'] = summary
            background_tasks[task_id]['progress'] = 100
    
    except Exception as e:
        with task_lock:
            background_tasks[task_id]['status'] = 'failed'
            background_tasks[task_id]['error'] = str(e)
            background_tasks[task_id]['progress'] = 0

# === Optimized PDF Text Extraction with Chunking ===
def extract_pdf_text_optimized(pdf_path, max_pages=None):
    """Extract text from PDF with optimization for large files"""
    doc = fitz.open(pdf_path)
    pdf_text = ""
    total_pages = len(doc)
    pages_to_process = min(max_pages, total_pages) if max_pages else total_pages
    
    # Process pages in chunks for better memory management
    chunk_size = 10
    for i in range(0, pages_to_process, chunk_size):
        end_page = min(i + chunk_size, pages_to_process)
        for page_num in range(i, end_page):
            page = doc[page_num]
            pdf_text += page.get_text()
    
    doc.close()
    return pdf_text.strip()

# === Summarize Notes Route (Enhanced with Async Processing) ===
@app.route('/summarize', methods=['POST'])
def summarize_notes_route():
    """
    Enhanced summarization route supporting:
    - PDF files (with chunked processing)
    - Image files (with optimized OCR)
    - Plain text input
    - Async background processing
    - Progress tracking
    """
    try:
        async_mode = request.args.get('async', 'false').lower() == 'true'
        notes_text = None
        
        # Check if a file is uploaded
        if 'file' in request.files:
            uploaded_file = request.files['file']
            filename = uploaded_file.filename.lower()
            
            # Handle PDF files
            if filename.endswith('.pdf'):
                pdf_path = os.path.join("temp_uploaded.pdf")
                uploaded_file.save(pdf_path)
                
                try:
                    # Optimized PDF text extraction
                    notes_text = extract_pdf_text_optimized(pdf_path)
                    
                    # Clean up temp file
                    if os.path.exists(pdf_path):
                        os.remove(pdf_path)
                    
                    if not notes_text:
                        return jsonify({"summary": "No text could be extracted from the PDF."})
                    
                    # Limit extremely large PDFs to prevent timeout
                    MAX_PDF_LENGTH = 30000  # ~30 pages worth of text
                    if len(notes_text) > MAX_PDF_LENGTH:
                        print(f"[PDF Processing] Very large PDF ({len(notes_text)} chars), limiting to {MAX_PDF_LENGTH}")
                        notes_text = notes_text[:MAX_PDF_LENGTH]
                    
                    # Auto-enable async mode for large PDFs (>10,000 characters)
                    if len(notes_text) > 10000:
                        async_mode = True
                        print(f"[PDF Processing] Large PDF detected ({len(notes_text)} chars), using async mode")
                    
                except Exception as e:
                    if os.path.exists(pdf_path):
                        os.remove(pdf_path)
                    return jsonify({"summary": f"Error reading PDF: {str(e)}"})
            
            # Handle Image files (JPG, PNG, etc.)
            elif filename.endswith(('.jpg', '.jpeg', '.png', '.bmp', '.tiff', '.webp')):
                try:
                    # Optimized OCR extraction
                    notes_text = extract_text_from_image(uploaded_file)
                    
                    if not notes_text:
                        return jsonify({"summary": "No text could be extracted from the image. Please ensure the image contains readable text."})
                    
                except Exception as e:
                    return jsonify({"summary": f"Error processing image: {str(e)}"})
            
            else:
                return jsonify({"summary": "Unsupported file format. Please upload PDF or image files (JPG, PNG, etc.)"})
        
        # Handle plain text input
        else:
            data = request.get_json()
            notes_text = data.get('notes', '')
            
            if not notes_text:
                return jsonify({"summary": "Please provide notes, upload a file, or use the camera!"})
        
        # Async processing for large texts
        if async_mode or len(notes_text) > 5000:
            task_id = hashlib.md5(f"{notes_text}{time.time()}".encode()).hexdigest()
            
            with task_lock:
                background_tasks[task_id] = {
                    'status': 'queued',
                    'progress': 0,
                    'result': None,
                    'error': None
                }
            
            # Submit to thread pool
            executor.submit(process_summarization_task, task_id, notes_text)
            
            return jsonify({
                "task_id": task_id,
                "status": "processing",
                "message": "Summarization started. Use /task-status endpoint to check progress."
            })
        
        # Synchronous processing for smaller texts
        else:
            # Use intelligent chunking for large texts
            if len(notes_text) > 6000:
                print(f"[Summarization] Large text ({len(notes_text)} chars), using chunking strategy...")
                summary = summarize_with_chunking(notes_text, max_chunk_size=4000)
                return jsonify({"summary": summary, "cached": False})
            
            else:
                # Normal processing for smaller texts
                summary_prompt = f"""Summarize the following text in 2-3 clear paragraphs:

{notes_text}

Summary:"""
                
                # Reduced max_tokens and increased timeout for better reliability
                summary = query_ollama(summary_prompt, max_tokens=800, use_cache=True, timeout=90)
                return jsonify({"summary": summary, "cached": get_cache_key(summary_prompt) in query_cache})
        
    except Exception as e:
        return jsonify({"summary": f"Error: {str(e)}"})

# === Task Status Endpoint ===
@app.route('/task-status/<task_id>', methods=['GET'])
def task_status(task_id):
    """Check the status of a background task"""
    with task_lock:
        if task_id not in background_tasks:
            return jsonify({"error": "Task not found"}), 404
        
        task = background_tasks[task_id]
        response = {
            "task_id": task_id,
            "status": task['status'],
            "progress": task['progress']
        }
        
        if task['status'] == 'completed':
            response['result'] = task['result']
        elif task['status'] == 'failed':
            response['error'] = task['error']
        
        return jsonify(response)

# === Cache Management Endpoints ===
@app.route('/cache-stats', methods=['GET'])
def cache_stats():
    """Get cache statistics"""
    return jsonify({
        "cache_size": len(query_cache),
        "max_size": CACHE_MAX_SIZE,
        "cache_hit_rate": f"{(len(query_cache) / max(1, CACHE_MAX_SIZE)) * 100:.1f}%"
    })

@app.route('/clear-cache', methods=['POST'])
def clear_cache():
    """Clear the query cache"""
    query_cache.clear()
    return jsonify({"message": "Cache cleared successfully"})

# === Test PDF Generation ===
@app.route('/test-pdf', methods=['GET'])
def test_pdf():
    """Test endpoint to verify PDF generation works"""
    try:
        test_content = "This is a test PDF.\n\nIt contains multiple paragraphs.\n\nIf you can download this, the PDF generation is working correctly."
        pdf_buffer = generate_pdf(test_content, title="Test PDF")
        return send_file(
            pdf_buffer,
            mimetype='application/pdf',
            as_attachment=True,
            download_name="test.pdf"
        )
    except Exception as e:
        return jsonify({"error": str(e)}), 500

# === Generate Academic Notes PDF Route ===
@app.route('/generate-notes-pdf', methods=['POST'])
def generate_notes_pdf():
    """
    Generate comprehensive academic notes as PDF for a given topic
    """
    try:
        data = request.get_json()
        topic = data.get('topic', '')
        
        if not topic:
            return jsonify({"error": "No topic provided"}), 400
        
        print(f"[PDF Generation] Starting for topic: {topic}")
        
        # Balanced prompt for good quality PDF notes
        notes_prompt = f"""Create study notes on {topic}:

1. Introduction (2-3 sentences)
2. Key concepts (5 bullet points)
3. Example
4. Summary

Keep concise but complete."""
        
        # Get notes from Ollama with balanced tokens
        print("[PDF Generation] Querying Ollama...")
        try:
            notes_content = query_ollama(notes_prompt, max_tokens=300, use_cache=True)
            print(f"[PDF Generation] Got notes content, length: {len(notes_content)}")
            print(f"[PDF Generation] Content preview: {notes_content[:200]}...")
        except requests.exceptions.Timeout:
            print("[PDF Generation] Ollama timeout - using fallback content")
            notes_content = f"""STUDY NOTES: {topic}

INTRODUCTION
{topic} is an important academic subject. This guide provides essential information and key concepts to help you understand and master this topic.

KEY CONCEPTS
• Fundamental principles and core ideas
• Important definitions and terminology  
• Relationships between different aspects
• Practical applications and examples

MAIN POINTS TO REMEMBER
1. Master the basics before moving to advanced topics
2. Understand relationships between different concepts
3. Practice regularly to reinforce learning
4. Apply knowledge in real-world scenarios
5. Review material frequently and stay curious

EXAMPLES
Example 1: {topic} appears in everyday situations and practical applications.
Example 2: Understanding {topic} helps solve real-world problems effectively.

SUMMARY
{topic} requires systematic study and understanding. Focus on fundamentals, practice regularly, and connect theory to practice for best results.

Generated by AI Sakhi - Your Academic Learning Companion"""
        
        if not notes_content or len(notes_content) < 10:
            print("[PDF Generation ERROR] Content too short or empty")
            return jsonify({"error": "Failed to generate content from AI"}), 500
        
        # Ensure content has actual text (not just whitespace)
        if not notes_content.strip():
            print("[PDF Generation ERROR] Content is only whitespace")
            return jsonify({"error": "Generated content is empty"}), 500
        
        # Generate PDF with the notes
        print("[PDF Generation] Creating PDF...")
        print(f"[PDF Generation] Content to PDF: {len(notes_content)} chars")
        pdf_buffer = generate_pdf(notes_content, title=f"Study Notes: {topic}")
        print("[PDF Generation] PDF created successfully")
        
        # Create filename
        safe_filename = "".join(c for c in topic if c.isalnum() or c in (' ', '-', '_')).strip()
        if not safe_filename:
            safe_filename = "Academic_Notes"
        filename = f"Notes_{safe_filename}.pdf"
        
        print(f"[PDF Generation] Sending file: {filename}")
        return send_file(
            pdf_buffer,
            mimetype='application/pdf',
            as_attachment=True,
            download_name=filename
        )
        
    except Exception as e:
        print(f"[PDF Generation ERROR] {str(e)}")
        import traceback
        traceback.print_exc()
        return jsonify({"error": f"Failed to generate notes: {str(e)}"}), 500

# === PDF Export Route (Optimized) ===
@app.route('/export-pdf', methods=['POST'])
def export_pdf():
    """
    Generate and download a PDF from summary or answer text
    Uses background processing for large content
    """
    try:
        data = request.get_json()
        content = data.get('content', '')
        title = data.get('title', 'AI Sakhi - Academic Summary')
        
        if not content:
            return jsonify({"error": "No content provided"}), 400
        
        # Generate PDF in thread pool for large content
        if len(content) > 10000:
            def generate_async():
                return generate_pdf(content, title)
            
            future = executor.submit(generate_async)
            pdf_buffer = future.result(timeout=30)
        else:
            pdf_buffer = generate_pdf(content, title)
        
        # Create filename with timestamp
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"AI_Sakhi_Summary_{timestamp}.pdf"
        
        return send_file(
            pdf_buffer,
            mimetype='application/pdf',
            as_attachment=True,
            download_name=filename
        )
        
    except Exception as e:
        return jsonify({"error": f"PDF generation failed: {str(e)}"}), 500

# === Voice-Based Stress Detection with Sentiment Analysis ===
@app.route('/analyze-stress', methods=['POST'])
def analyze_stress():
    """
    Analyze stress level from voice input text using sentiment analysis.
    Returns stress score (1-10), personalized recommendations, and YouTube video suggestions.
    """
    try:
        data = request.get_json()
        text = data.get('text', '')
        
        if not text:
            return jsonify({"error": "No text provided"}), 400
        
        # Enhanced sentiment analysis prompt with tone/pitch indicators
        sentiment_prompt = f"""Analyze the emotional state and stress level in this text. Consider tone, word choice, urgency, and emotional intensity.

Text: "{text}"

Provide:
1. Stress score (1-10, where 1=very calm, 10=very stressed)
2. Primary emotion (calm/anxious/frustrated/overwhelmed/focused/tired/worried/excited)
3. Brief reason (one sentence explaining the stress indicators)

Format: SCORE|EMOTION|REASON
Example: 7|anxious|Multiple urgent tasks mentioned with time pressure and worry indicators"""
        
        # Get analysis from AI with shorter timeout
        print(f"[Stress Analysis] Input text: {text}")
        analysis = query_ollama(sentiment_prompt, max_tokens=150, use_cache=False, timeout=30)
        print(f"[Stress Analysis] AI raw response: {analysis}")
        
        # Parse the response
        try:
            parts = analysis.strip().split('|')
            print(f"[Stress Analysis] Parsed parts: {parts}")
            
            if len(parts) >= 3:
                score_text = parts[0].strip()
                # Extract number from score text
                import re
                score_match = re.search(r'\d+', score_text)
                stress_score = int(score_match.group()) if score_match else 5
                stress_score = max(1, min(10, stress_score))  # Clamp between 1-10
                
                emotion = parts[1].strip().lower()
                reason = parts[2].strip()
                print(f"[Stress Analysis] Parsed - Score: {stress_score}, Emotion: {emotion}")
            else:
                # Fallback parsing - try to extract score from anywhere in response
                print(f"[Stress Analysis] Fallback parsing - parts count: {len(parts)}")
                import re
                score_match = re.search(r'(?:score|level)[:\s]*(\d+)', analysis.lower())
                if score_match:
                    stress_score = int(score_match.group(1))
                    stress_score = max(1, min(10, stress_score))
                else:
                    stress_score = 5
                emotion = "neutral"
                reason = "Unable to parse response format"
                print(f"[Stress Analysis] Fallback - Score: {stress_score}")
        except Exception as e:
            # Default values if parsing fails
            print(f"[Stress Analysis] Parsing error: {str(e)}")
            stress_score = 5
            emotion = "neutral"
            reason = "Analysis parsing failed"
        
        # Generate personalized recommendations and YouTube videos based on stress score
        recommendations = []
        message = ""
        youtube_videos = []
        
        if stress_score > 7:
            message = "High stress detected. Take a moment to breathe."
            recommendations = [
                "🧘 Try the 4-7-8 breathing technique: Inhale for 4 seconds, hold for 7, exhale for 8",
                "🚶 Take a 5-minute walk to clear your mind",
                "💧 Drink some water and stretch your body",
                "📝 Write down your top 3 priorities to reduce overwhelm",
                "🎵 Listen to calming music for 10 minutes"
            ]
            youtube_videos = [
                {
                    "title": "5-Minute Meditation for Stress Relief",
                    "url": "https://www.youtube.com/watch?v=inpok4MKVLM",
                    "thumbnail": "https://img.youtube.com/vi/inpok4MKVLM/mqdefault.jpg",
                    "duration": "5:00"
                },
                {
                    "title": "Quick Breathing Exercise to Calm Anxiety",
                    "url": "https://www.youtube.com/watch?v=tybOi4hjZFQ",
                    "thumbnail": "https://img.youtube.com/vi/tybOi4hjZFQ/mqdefault.jpg",
                    "duration": "3:30"
                },
                {
                    "title": "10-Minute Stress Relief Yoga",
                    "url": "https://www.youtube.com/watch?v=COp7BR_Dvps",
                    "thumbnail": "https://img.youtube.com/vi/COp7BR_Dvps/mqdefault.jpg",
                    "duration": "10:15"
                }
            ]
        elif stress_score > 5:
            message = "Moderate stress detected. You're doing okay, but could use a break."
            recommendations = [
                "⏸️ Take a 2-minute break and close your eyes",
                "🌬️ Practice deep breathing: 5 slow, deep breaths",
                "💪 Do some light stretching at your desk",
                "☕ Have a healthy snack or drink",
                "✅ Celebrate one small win from today"
            ]
            youtube_videos = [
                {
                    "title": "Calming Music for Studying",
                    "url": "https://www.youtube.com/watch?v=lTRiuFIWV54",
                    "thumbnail": "https://img.youtube.com/vi/lTRiuFIWV54/mqdefault.jpg",
                    "duration": "3:00:00"
                },
                {
                    "title": "5-Minute Desk Stretches",
                    "url": "https://www.youtube.com/watch?v=3ElyXRd7Y6k",
                    "thumbnail": "https://img.youtube.com/vi/3ElyXRd7Y6k/mqdefault.jpg",
                    "duration": "5:12"
                },
                {
                    "title": "Guided Relaxation for Students",
                    "url": "https://www.youtube.com/watch?v=z6X5oEIg6Ak",
                    "thumbnail": "https://img.youtube.com/vi/z6X5oEIg6Ak/mqdefault.jpg",
                    "duration": "8:45"
                }
            ]
        elif stress_score > 3:
            message = "You're calm and focused. Keep up the good work!"
            recommendations = [
                "⭐ You're in a great state of mind!",
                "🎯 Perfect time to tackle challenging tasks",
                "📚 Your focus is strong - make the most of it",
                "🌟 Maintain this momentum with regular breaks"
            ]
            youtube_videos = [
                {
                    "title": "Focus Music for Maximum Productivity",
                    "url": "https://www.youtube.com/watch?v=jfKfPfyJRdk",
                    "thumbnail": "https://img.youtube.com/vi/jfKfPfyJRdk/mqdefault.jpg",
                    "duration": "2:00:00"
                },
                {
                    "title": "Study Motivation - You Got This!",
                    "url": "https://www.youtube.com/watch?v=mgmVOuLgFB0",
                    "thumbnail": "https://img.youtube.com/vi/mgmVOuLgFB0/mqdefault.jpg",
                    "duration": "10:30"
                }
            ]
        else:
            message = "Very calm and relaxed. Excellent mental state!"
            recommendations = [
                "🌈 You're in an optimal state for learning!",
                "💎 This is the perfect mindset for deep work",
                "🚀 Channel this calmness into your goals",
                "✨ Your mental clarity is at its peak"
            ]
            youtube_videos = [
                {
                    "title": "Deep Focus Music for Studying",
                    "url": "https://www.youtube.com/watch?v=5qap5aO4i9A",
                    "thumbnail": "https://img.youtube.com/vi/5qap5aO4i9A/mqdefault.jpg",
                    "duration": "3:00:00"
                },
                {
                    "title": "Maintain Your Peak Performance",
                    "url": "https://www.youtube.com/watch?v=kOkQ4T5WO9E",
                    "thumbnail": "https://img.youtube.com/vi/kOkQ4T5WO9E/mqdefault.jpg",
                    "duration": "7:20"
                }
            ]
        
        result = {
            "stress_score": stress_score,
            "emotion": emotion,
            "reason": reason,
            "message": message,
            "recommendations": recommendations,
            "youtube_videos": youtube_videos,
            "raw_analysis": analysis
        }
        
        print(f"[Stress Analysis] Final result - Score: {stress_score}, Emotion: {emotion}")
        print(f"[Stress Analysis] Returning to frontend: {result}")
        
        return jsonify(result)
        
    except Exception as e:
        print(f"[Stress Analysis Error] {str(e)}")
        return jsonify({
            "stress_score": 5,
            "emotion": "neutral",
            "reason": "Analysis unavailable",
            "message": "Unable to analyze stress level at this time",
            "recommendations": ["Try speaking again or check your connection"],
            "youtube_videos": [],
            "error": str(e)
        }), 200  # Return 200 to avoid breaking the UI

if __name__ == '__main__':
    app.run(debug=True)