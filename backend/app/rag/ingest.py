import logging
from app.core.logging import setup_logging
from app.rag.kb_loader import load_pdf_files
from app.rag.pdf_reader import extract_text_by_page
from app.rag.chunker import chunk_text
from app.rag.embedder import embed_texts
from app.rag.vector_store import build_faiss_index
from app.rag.persist import save_faiss_index, save_metadata
from app.rag.store_loader import load_index_and_metadata

setup_logging()

logger = logging.getLogger("rag.ingest")


def run_ingestion():
    logger.info("Starting ingestion pipeline")

    pdf_files = load_pdf_files()
    logger.info(f"{len(pdf_files)} PDF files loaded for ingestion")

    all_texts = []
    metadata = []

    for pdf in pdf_files:
        pages = extract_text_by_page(pdf)

        for page in pages:
            chunks = chunk_text(page["text"])

            for chunk in chunks:
                all_texts.append(chunk["text"])
                metadata.append(
                    {
                        "source_file": pdf.name,
                        "page_number": page["page_number"],
                        "chunk_index": chunk["chunk_index"],
                        "text": chunk["text"],
                    }
                )

    logger.info(f"Total chunks to embed: {len(all_texts)}")

    embeddings = embed_texts(all_texts)

    index = build_faiss_index(embeddings)

    save_faiss_index(index)
    save_metadata(metadata)

    index2, metadata2 = load_index_and_metadata()
    logger.info(f"Reload verification ok: {index2.ntotal} vectors")
    
    logger.info("Ingestion pipeline finished successfully")


if __name__ == "__main__":
    run_ingestion()
