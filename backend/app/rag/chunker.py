import logging
from app.core.config import settings

logger = logging.getLogger("rag.chunker")


def chunk_text(text: str):
    chunk_size = settings.CHUNK_SIZE
    overlap = settings.CHUNK_OVERLAP

    chunks = []
    start = 0
    chunk_index = 0

    text_length = len(text)

    while start < text_length:
        end = start + chunk_size
        chunk = text[start:end]

        chunks.append(
            {
                "chunk_index": chunk_index,
                "text": chunk.strip(),
            }
        )

        chunk_index += 1
        start = end - overlap

        if start < 0:
            start = 0

    logger.info(f"Created {len(chunks)} chunks")

    return chunks
