import logging
from sentence_transformers import SentenceTransformer

logger = logging.getLogger("rag.embedder")

_model = None


def get_embedding_model():
    global _model
    if _model is None:
        logger.info("Loading sentence-transformer model")
        _model = SentenceTransformer("all-MiniLM-L6-v2")
    return _model


def embed_texts(texts: list[str]):
    model = get_embedding_model()
    embeddings = model.encode(texts, show_progress_bar=False)
    logger.info(f"Generated embeddings: {embeddings.shape}")
    return embeddings
