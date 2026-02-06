import logging
import numpy as np
from app.core.config import settings

logger = logging.getLogger("rag.retriever")


def search_index(index, metadata, query_embedding: np.ndarray, top_k: int):
    if index.ntotal == 0:
        logger.warning("FAISS index is empty")
        return []

    if query_embedding.shape[0] != 1:
        raise ValueError("Query embedding must have shape (1, dim)")

    logger.info(f"Running FAISS search with top_k={top_k}")

    distances, indices = index.search(query_embedding, top_k)

    results = []

    for rank, idx in enumerate(indices[0]):
        if idx == -1:
            continue

        distance = float(distances[0][rank])

        if distance > settings.MAX_DISTANCE:
            logger.info(
                f"Discarding result idx={idx} due to high distance ({distance:.4f})"
            )
            continue

        result = metadata[idx].copy()
        result["distance"] = distance
        result["rank"] = rank

        results.append(result)

    if not results:
        logger.warning("No retrieval results passed similarity threshold")

    logger.info(f"Retrieved {len(results)} confident results")
    return results
