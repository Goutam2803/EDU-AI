from app.core.embeddings import embed_query
from app.db.vector_store import vector_db

def retrieve(question: str, k: int = 3):
    if vector_db.index.ntotal == 0:
        return []

    query_embedding = embed_query(question)

    try:
        results = vector_db.search(query_embedding, top_k=k)
    except Exception:
        return []

    return results or []
