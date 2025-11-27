import requests
import json
import fitz  # PyMuPDF
import os

# --- Function to query Ollama API ---
def query_ollama(prompt, model=os.getenv("OLLAMA_MODEL", "llama3.2:latest")):
    url = "http://localhost:11434/api/generate"

    model_params = {
        "temperature": 0.7,
        "top_p": 0.9,
        "num_predict": 150,
    }

    payload = {
        "model": model,
        "prompt": prompt,
        "stream": False,
        "options": {
            "temperature": model_params["temperature"],
            "top_p": model_params["top_p"],
            "num_predict": model_params["num_predict"],
        },
    }

    response = requests.post(url, json=payload)
    if response.status_code == 200:
        result = response.json()
        return result.get("response", "").strip()
    else:
        raise Exception(f"Error {response.status_code}: {response.text}")

# --- Function to extract text from PDF ---
def extract_pdf_text(pdf_path):
    doc = fitz.open(pdf_path)
    pdf_text = ""
    for page_num in range(len(doc)):
        page = doc[page_num]
        pdf_text += page.get_text()
    return pdf_text.strip()

# --- Summarization Logic ---
def summarize_pdf(pdf_path, model=os.getenv("OLLAMA_MODEL", "llama3.2:latest")):
    pdf_text = extract_pdf_text(pdf_path)

    if not pdf_text:
        return "No text could be extracted from the PDF."

    prompt = f"""
You are a helpful summarization assistant.
Read the following text carefully and summarize it in around 100 words.
Keep the summary concise, clear, and relevant.

TEXT TO SUMMARIZE:
<<<
{pdf_text}
>>>
"""

    summary = query_ollama(prompt, model=model)
    return summary

# --- Run the summarizer directly ---
if __name__ == "__main__":
    pdf_path = input("Enter the path of the PDF file to summarize: ").strip()

    try:
        summary = summarize_pdf(pdf_path)
        print("\n--- SUMMARY OUTPUT ---\n")
        print(summary)
        print("\nWord count:", len(summary.split()))
    except Exception as e:
        print("Error:", e)