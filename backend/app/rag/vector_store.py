import logging
import faiss
import numpy as np

logger = logging.getLogger("rag.faiss")


def build_faiss_index(embeddings: np.ndarray):
    if embeddings.size == 0:
        raise ValueError("No embeddings provided to FAISS")

    dimension = embeddings.shape[1]
    logger.info(f"Building FAISS index with dimension {dimension}")

    index = faiss.IndexFlatL2(dimension)
    index.add(embeddings)

    logger.info(f"FAISS index built with {index.ntotal} vectors")
    return index
