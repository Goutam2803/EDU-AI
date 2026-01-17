from fastapi import APIRouter, Query
from app.rag.retriever import retrieve
from app.rag.generator import generate_answer
from app.core.ollama_llm import call_llm
from app.prompts.quiz_prompts import QUIZ_GENERATION_PROMPT
import json

router = APIRouter()


@router.post("/learn")
def learn(
    question: str = Query(...),
    difficulty: str = "easy",
    n: int = 5
):
    # 1️⃣ Retrieve context
    chunks = retrieve(question)

    if not chunks:
        return {"error": "No relevant content found."}

    context = "\n".join(chunks)

    # 2️⃣ Answer the question FIRST
    answer = generate_answer(question, chunks)

    # 3️⃣ Generate quiz based on SAME context
    quiz_prompt = QUIZ_GENERATION_PROMPT.format(
        context=context,
        difficulty=difficulty,
        n=n
    )

    quiz_response = call_llm(quiz_prompt)

    quiz = json.loads(quiz_response)

    return {
        "question": question,
        "answer": answer,
        "quiz": quiz
    }
