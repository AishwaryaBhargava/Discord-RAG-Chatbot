import logging
from app.core.config import settings
from app.rag.store_loader import load_index_and_metadata
from app.rag.query_embedder import embed_query
from app.rag.retriever import search_index

logger = logging.getLogger("services.retrieval")

_index = None
_metadata = None


def _load_store_once():
    global _index, _metadata
    if _index is None or _metadata is None:
        logger.info("Loading FAISS index and metadata into memory")
        _index, _metadata = load_index_and_metadata()


def retrieve_context(query: str):
    if not query or not query.strip():
        logger.warning("Empty query received for retrieval")
        return []

    _load_store_once()

    query_embedding = embed_query(query)

    results = search_index(
        index=_index,
        metadata=_metadata,
        query_embedding=query_embedding,
        top_k=settings.TOP_K,
    )

    return results
