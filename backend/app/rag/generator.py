import requests

OLLAMA_URL = "http://localhost:11434/api/generate"
MODEL_NAME = "phi3"

def generate_answer(question: str, contexts: list):
    if not contexts:
        return "Answer not found in the document."

    context_text = "\n\n".join(contexts)

    prompt = f"""
Answer the question using ONLY the context below.

Rules:
- Be concise (1–2 sentences).
- If answer not in context, say: "Answer not found in the document."

Context:
{context_text}

Question:
{question}

Answer:
"""

    payload = {
        "model": MODEL_NAME,
        "prompt": prompt,
        "stream": False
    }

    try:
        response = requests.post(OLLAMA_URL, json=payload, timeout=60)
        response.raise_for_status()
        return response.json()["response"].strip()

    except Exception as e:
        return f"LLM error: {str(e)}"
