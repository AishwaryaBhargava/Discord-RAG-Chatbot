import logging
from app.rag.embedder import embed_texts

logger = logging.getLogger("rag.query")


def embed_query(query: str):
    if not query or not query.strip():
        raise ValueError("Query is empty")

    logger.info("Embedding user query")
    embedding = embed_texts([query])

    # embed_texts returns shape (1, dim)
    return embedding
