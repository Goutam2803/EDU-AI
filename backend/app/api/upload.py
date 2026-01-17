import os
from fastapi import APIRouter, UploadFile, File
from app.ingestion.pdf_loader import load_pdf
from app.processing.chunker import chunk_text
from app.core.embeddings import embed_texts
from app.db.vector_store import vector_db

router = APIRouter()

UPLOAD_DIR = "data/uploads"
os.makedirs(UPLOAD_DIR, exist_ok=True)


@router.post("/upload/pdf")
async def upload_pdf(file: UploadFile = File(...)):
    """
    Upload a PDF, extract text, chunk it,
    embed chunks, and store them in the shared vector DB.
    """

    # 1️⃣ Save file
    file_path = os.path.join(UPLOAD_DIR, file.filename)
    with open(file_path, "wb") as f:
        f.write(await file.read())

    # 2️⃣ Load text from PDF
    text = load_pdf(file_path)

    if not text.strip():
        return {
            "filename": file.filename,
            "message": "PDF uploaded but no text could be extracted",
            "total_chunks": 0
        }

    # 3️⃣ Chunk text
    chunks = chunk_text(text)

    # 4️⃣ Generate embeddings
    embeddings = embed_texts(chunks)

    # 5️⃣ Store in SHARED vector DB
    vector_db.add(embeddings, chunks)

    # 6️⃣ Response
    return {
        "filename": file.filename,
        "message": "PDF uploaded, processed, and indexed successfully",
        "total_chunks": len(chunks),
        "sample_chunk": chunks[0][:500]
    }
