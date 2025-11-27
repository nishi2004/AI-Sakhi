import fitz
import os

pdf_file = "3 orchard establishment.pdf"
if os.path.exists(pdf_file):
    doc = fitz.open(pdf_file)
    print(f"PDF: {pdf_file}")
    print(f"Pages: {len(doc)}")
    
    text = ""
    for page in doc:
        text += page.get_text()
    
    print(f"Total text length: {len(text)} characters")
    print(f"Will trigger chunking: {len(text) > 6000}")
    print(f"Will use async mode: {len(text) > 5000}")
    
    doc.close()
else:
    print(f"PDF file not found: {pdf_file}")
