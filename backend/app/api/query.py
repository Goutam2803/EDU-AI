from fastapi import APIRouter, Query
from app.rag.retriever import retrieve
from app.rag.generator import generate_answer
from app.state import LAST_EXPLANATION   # ✅ IMPORT HERE

router = APIRouter()


@router.post("/ask")
def ask_question(
    question: str = Query(..., description="User question")
):
    # 1️⃣ Retrieve chunks
    chunks = retrieve(question)

    # 2️⃣ Generate answer
    answer = generate_answer(question, chunks)

    # 3️⃣ STORE explanation for quiz
    LAST_EXPLANATION["text"] = answer   # ✅ PASTE THIS LINE HERE

    # 4️⃣ Return response
    return {
        "question": question,
        "answer": answer,
        "used_chunks": len(chunks)
    }
