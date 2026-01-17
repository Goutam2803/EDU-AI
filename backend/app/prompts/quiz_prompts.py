QUIZ_PROMPT = """
You are an examiner.

Based ONLY on the explanation below, generate {n} multiple-choice questions.

Rules:
- Each question must have 4 options (A,B,C,D)
- Return ONLY valid JSON
- No markdown
- No explanations
- No trailing text

FORMAT (STRICT JSON):
{{
  "questions": [
    {{
      "id": 1,
      "question": "...",
      "options": {{
        "A": "...",
        "B": "...",
        "C": "...",
        "D": "..."
      }},
      "answer": "A"
    }}
  ]
}}

Explanation:
{explanation}
"""

# =========================
# SIMPLIFIED EXPLANATION PROMPT
# =========================

SIMPLIFY_PROMPT = """
Explain the following content in very simple terms.

Rules:
- Use very short sentences
- No technical jargon
- Explain like teaching a beginner
- Do not add examples unless necessary
- Do not ask questions

Content:
{explanation}
"""

