import requests
import json
import fitz


def query_ollama(prompt, model="tinyllama"):
    model_params = {
    "model": "tinyllama",        # name of the model
    "temperature": 0.9,          # creativity: 0.0 = deterministic, 1.0 = creative
    "max_tokens": 500,           # max tokens to generate
    "top_p": 0.9,                # nucleus sampling
    "stop": ["\n\n"],            # optional stop sequences
    }
    url = "http://localhost:11434/api/generate"  # Ollama runs API on this port
    payload = {
        "model": model,
        "prompt": prompt,
        "stream": False,  # Set True if you want token streaming
        **model_params
    }

    response = requests.post(url, json=payload, stream=False)

    if response.status_code == 200:
        result = response.json()
        return result.get("response", "")
    else:
        raise Exception(f"Error {response.status_code}: {response.text}")


# Example usage
if __name__ == "__main__":
    # user_prompt = "Explain quantum computing in simple terms."
    
    user_prompt = input("Ask me something ? ") 
    
#     input_file = "quantum_physics.pdf"
#     doc = fitz.open(input_file)
    
# # Extract text from all pages
#     pdf_text = ""
#     for page_num in range(len(doc)):
#         page = doc[page_num]
#         pdf_text += f"\n--- Page {page_num+1} ---\n"
#         pdf_text += page.get_text()
        
#     prompt = """
#     You are a helpful, concise assistant. Read the INPUT_DATA below and summarize the same in 80 words.

#     INPUT_DATA:
#     <<<
#     {pdf_text}
#     >>>

#     """
#     output = query_ollama(pdf_text)
    output = query_ollama(user_prompt)
    print("LLaMA2 Response:\n", output)
    print(f"Length of Output : {len(output.split())}")