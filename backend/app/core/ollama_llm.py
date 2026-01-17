import requests

OLLAMA_URL = "http://localhost:11434/api/generate"
MODEL_NAME = "phi3"


def call_llm(prompt: str) -> str:
    response = requests.post(
        OLLAMA_URL,
        json={
            "model": MODEL_NAME,
            "prompt": prompt,
            "stream": False,
            "options": {
                "num_predict": 1024,   # 🔥 prevents cut-off JSON
                "temperature": 0.2
            }
        },
        timeout=180
    )

    response.raise_for_status()
    return response.json().get("response", "").strip()
