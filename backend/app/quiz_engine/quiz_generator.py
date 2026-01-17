from app.core.llm import call_gpt

def generate_quiz(contexts: list, difficulty: str = "easy", n: int = 5):
    if not contexts:
        return []

    context_text = "\n\n".join(contexts)

    prompt = f"""
You are an exam question generator.

Rules:
- Generate {n} multiple choice questions.
- Difficulty: {difficulty}
- Each question must have 4 options (A, B, C, D).
- Clearly mention the correct option.
- Do NOT explain answers.
- Questions must be strictly based on the context.
- Output must be valid JSON ONLY.

JSON format:
[
  {{
    "question": "...",
    "options": {{
      "A": "...",
      "B": "...",
      "C": "...",
      "D": "..."
    }},
    "correct_answer": "A"
  }}
]

Context:
{context_text}

Generate quiz:
"""

    response = call_gpt(prompt)

    # Safe parse (Phi-3 sometimes adds text)
    try:
        import json
        return json.loads(response)
    except Exception:
        return []
